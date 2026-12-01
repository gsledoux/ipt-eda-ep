importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");

let estado = null;
let bytes = null;

function escrever(texto) {
  self.postMessage({ tipo: "texto", texto: String(texto) });
}

function pedirLinha() {
  Atomics.store(estado, 0, 0);
  self.postMessage({ tipo: "precisa" });
  Atomics.wait(estado, 0, 0);
  const codigo = Atomics.load(estado, 0);
  if (codigo === 2) {
    return null;
  }
  const n = Atomics.load(estado, 1);
  return new TextDecoder().decode(bytes.slice(0, n));
}

self.escrever = escrever;
self.pedirLinha = pedirLinha;

async function carregarModulos(pyodide) {
  const resposta = await fetch("modulos.txt");
  const caminhos = (await resposta.text()).split("\n");
  for (let i = 0; i < caminhos.length; i++) {
    const caminho = caminhos[i].trim();
    if (!caminho) {
      continue;
    }
    const arquivo = await fetch(caminho);
    const codigo = await arquivo.text();
    const destino = "/jogo/" + caminho;
    const pasta = destino.slice(0, destino.lastIndexOf("/"));
    pyodide.FS.mkdirTree(pasta);
    pyodide.FS.writeFile(destino, codigo);
  }
}

self.onmessage = async (evento) => {
  if (evento.data.tipo !== "iniciar") {
    return;
  }
  estado = new Int32Array(evento.data.estado);
  bytes = new Uint8Array(evento.data.bytes);
  try {
    const pyodide = await loadPyodide({
      indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/",
    });
    await carregarModulos(pyodide);
    escrever("Pode jogar.\n\n");
    await pyodide.runPythonAsync(`
import builtins
import sys
from js import escrever, pedirLinha

class Saida:
    def write(self, texto):
        escrever(texto)
        return len(texto)

    def flush(self):
        pass

sys.stdout = Saida()
sys.stderr = Saida()
sys.path.insert(0, "/jogo")

def entrada(prompt=""):
    if prompt:
        escrever(prompt)
    linha = pedirLinha()
    if linha is None:
        escrever("\\nVocê saiu.\\n")
        raise SystemExit
    escrever(linha + "\\n")
    return linha

builtins.input = entrada
import ep.app
ep.app.rodar()
`);
    escrever("\nFim da partida.\n");
  } catch (erro) {
    const msg = String(erro);
    if (msg.indexOf("SystemExit") === -1) {
      escrever("\nNão consegui continuar: " + msg + "\n");
    }
  }
  self.postMessage({ tipo: "fim" });
};
