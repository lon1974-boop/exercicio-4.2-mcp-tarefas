# Exercício 4.2 · Servidor MCP de tarefas

**Aluno** Lucimar Oliveira do Nascimento  
**Disciplina** IDP-TD 2026

O servidor MCP usa o transporte `stdio` para receber chamadas de ferramentas. Ele envia as operações de criação e listagem por HTTP à API de tarefas que roda em `localhost:8000`. [API do exercício 4.1](https://github.com/lon1974-boop/exercicio-4.1-api-tarefas)

O MCP permite ao agente criar uma tarefa chamando `criar_tarefa(titulo)`, sem precisar escolher a rota, o método HTTP ou o formato do corpo da requisição.

As dependências usam a série 1.x do SDK MCP. Essa série inclui o `FastMCP` importado no exemplo do tutorial.
