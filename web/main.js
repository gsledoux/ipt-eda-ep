const tela = document.getElementById("tela");
const iniciar = document.getElementById("iniciar");
const formulario = document.getElementById("comando");
const campo = document.getElementById("linha");
const sair = document.getElementById("sair");

let worker = null;
let estado = null;
let bytes = null;
let esperando = false;

function escrever(texto) {
  tela.textContent += texto;
  tela.scrollTop = tela.scrollHeight;
}

function enviar(texto, codigo) {
  const codificado = new TextEncoder().encode(texto);
  const n = Math.min(codificado.length, bytes.length);
  bytes.set(codificado.subarray(0, n), 0);
  Atomics.store(estado, 1, n);
  Atomics.store(estado, 0, codigo);
  Atomics.notify(estado, 0);
  esperando = false;
}

function encerrarTela() {
  formulario.hidden = true;
  iniciar.hidden = false;
  iniciar.textContent = "Jogar de novo";
  iniciar.disabled = false;
}

async function prepararPagina() {
  if (window.crossOriginIsolated || !navigator.serviceWorker) {
    return;
  }
  const tentativas = Number(sessionStorage.getItem("coi") || "0");
  if (tentativas >= 2) {
    return;
  }
  sessionStorage.setItem("coi", String(tentativas + 1));
  await navigator.serviceWorker.register("coi-serviceworker.js");
  if (!navigator.serviceWorker.controller) {
    await new Promise((resolve) => {
      navigator.serviceWorker.addEventListener("controllerchange", resolve, { once: true });
    });
  }
  sessionStorage.setItem("comecar", "1");
  location.reload();
}

function iniciarJogo() {
  if (!window.crossOriginIsolated) {
    escrever("Não deu para abrir o jogo nesta aba. Recarregue a página e clique em Iniciar de novo.\n");
    return;
  }
  iniciar.disabled = true;
  tela.textContent = "";
  formulario.hidden = false;
  campo.value = "";
  campo.focus();
  escrever("Carregando Python no navegador...\n");

  const memoriaEstado = new SharedArrayBuffer(8);
  const memoriaTexto = new SharedArrayBuffer(2048);
  estado = new Int32Array(memoriaEstado);
  bytes = new Uint8Array(memoriaTexto);
  worker = new Worker("worker.js");
  worker.onmessage = (evento) => {
    if (evento.data.tipo === "texto") {
      escrever(evento.data.texto);
    }
    if (evento.data.tipo === "precisa") {
      esperando = true;
      campo.focus();
    }
    if (evento.data.tipo === "fim") {
      worker = null;
      encerrarTela();
    }
  };
  worker.postMessage({ tipo: "iniciar", estado: memoriaEstado, bytes: memoriaTexto });
}

formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
  if (!esperando) {
    return;
  }
  const texto = campo.value;
  campo.value = "";
  enviar(texto, 1);
});

sair.addEventListener("click", () => {
  if (worker && esperando) {
    enviar("", 2);
    return;
  }
  if (worker) {
    worker.terminate();
    worker = null;
    escrever("\nVocê saiu.\n");
    encerrarTela();
  }
});

iniciar.addEventListener("click", () => {
  prepararPagina().then(() => {
    if (window.crossOriginIsolated) {
      iniciarJogo();
    }
  });
});

if (sessionStorage.getItem("comecar") === "1" && window.crossOriginIsolated) {
  sessionStorage.removeItem("comecar");
  sessionStorage.removeItem("coi");
  iniciarJogo();
}
