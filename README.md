# Exercício 4.2 · Servidor MCP de tarefas

**Aluno** Lucimar Oliveira do Nascimento  
**Disciplina** IDP-TD 2026

O servidor MCP usa o transporte `stdio` para receber chamadas de ferramentas. Ele envia as operações de criação e listagem por HTTP à API de tarefas que roda em `localhost:8000`. [API do exercício 4.1](https://github.com/lon1974-boop/exercicio-4.1-api-tarefas)

O MCP permite ao agente criar uma tarefa chamando `criar_tarefa(titulo)`, sem precisar escolher a rota, o método HTTP ou o formato do corpo da requisição.

As dependências usam a série 1.x do SDK MCP. Essa série inclui o `FastMCP` importado no exemplo do tutorial.

## Testar localmente

Em um terminal, abra o repositório do 4.1 e deixe a API rodando na porta 8000.

```bash
python -m uvicorn app.main:app --port 8000
```

Em outro terminal, abra o repositório do 4.2, ative o ambiente virtual e execute:

```bash
python -m pip install -r requirements.txt
python cliente_teste.py
```

O cliente inicia o servidor MCP via `stdio`, lista as ferramentas, cria uma tarefa e consulta a lista. Ele imprime um único JSON com `tools`, `criar_resultado` e `listar_resultado`.

## Validar com o autograde

Com a API do 4.1 rodando e as dependências do 4.2 disponíveis no Python do terminal, execute na pasta do 4.2:

```bash
autograde validar 4.2
```
