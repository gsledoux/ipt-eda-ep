const tela = document.getElementById("tela");
const iniciar = document.getElementById("iniciar");
let pendente = "";

function escrever(texto) {
  pendente += texto;
  tela.textContent += texto;
  tela.scrollTop = tela.scrollHeight;
}

function pedirLinha() {
  const msg = pendente.trim() || "Verídia — digite a opção e confirme";
  pendente = "";
  const linha = window.prompt(msg);
  if (linha === null) {
    return "";
  }
  return linha;
}

window.escrever = escrever;
window.pedirLinha = pedirLinha;

async function carregarModulos(pyodide) {
  const resposta = await fetch("modulos.txt");
  if (!resposta.ok) {
    throw new Error("Não achei a lista de arquivos do jogo.");
  }
  const caminhos = (await resposta.text())
    .split("\n")
    .map((linha) => linha.trim())
    .filter((linha) => linha.length > 0);

  for (const caminho of caminhos) {
    const arquivo = await fetch(caminho);
    if (!arquivo.ok) {
      throw new Error("Não achei " + caminho);
    }
    const codigo = await arquivo.text();
    const destino = "/jogo/" + caminho;
    const pasta = destino.slice(0, destino.lastIndexOf("/"));
    pyodide.FS.mkdirTree(pasta);
    pyodide.FS.writeFile(destino, codigo);
  }
}

async function iniciarJogo() {
  iniciar.disabled = true;
  tela.textContent = "";
  escrever("Carregando Python no navegador...\n");

  try {
    const pyodide = await loadPyodide();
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
    escrever(linha + "\\n")
    return linha

builtins.input = entrada
import ep.app
ep.app.rodar()
`);
    escrever("\nFim da partida.\n");
  } catch (erro) {
    escrever("\nNão consegui continuar: " + erro + "\n");
  }

  iniciar.textContent = "Jogar de novo";
  iniciar.disabled = false;
  iniciar.onclick = () => location.reload();
}

iniciar.addEventListener("click", iniciarJogo);
