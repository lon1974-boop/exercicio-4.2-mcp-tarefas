import httpx
from mcp.server.fastmcp import FastMCP

API_URL = "http://localhost:8000"
mcp = FastMCP("tarefas-mcp", log_level="WARNING")
Tarefa = dict[str, int | str | bool]


@mcp.tool()
def criar_tarefa(titulo: str) -> Tarefa:
    """Cria uma tarefa na API de tarefas e devolve a tarefa criada."""
    resposta = httpx.post(f"{API_URL}/tarefas", json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list[Tarefa]:
    """Lista as tarefas cadastradas na API de tarefas."""
    resposta = httpx.get(f"{API_URL}/tarefas", timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
