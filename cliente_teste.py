import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult


def ler_resultado(nome: str, resposta: CallToolResult) -> dict:
    if resposta.isError or resposta.structuredContent is None:
        detalhes = [item.text for item in resposta.content if item.type == "text"]
        raise RuntimeError(f"{nome}: {', '.join(detalhes) or 'resposta sem dados estruturados'}")
    return resposta.structuredContent


async def main() -> dict:
    servidor = Path(__file__).with_name("servidor_mcp.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(servidor)])
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            ferramentas = await sessao.list_tools()
            criacao = await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            tarefa = ler_resultado("criar_tarefa", criacao)
            listagem = await sessao.call_tool("listar_tarefas", {})
            tarefas = ler_resultado("listar_tarefas", listagem)["result"]
            return {
                "tools": [tool.name for tool in ferramentas.tools],
                "criar_resultado": tarefa,
                "listar_resultado": tarefas,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
