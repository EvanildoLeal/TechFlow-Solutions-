# TechFlow Solutions – Sistema de Gerenciamento de Tarefas Ágil

## Objetivo
Desenvolver um sistema de gerenciamento de tarefas para uma startup de logística,
permitindo acompanhamento do fluxo de trabalho em tempo real, priorização de tarefas
críticas e monitoramento do desempenho da equipe.

## Escopo
- CRUD de tarefas com os campos: id, título, descrição, status (todo/doing/done),
  prioridade (low/medium/high).
- Gestão de mudanças: adição do campo "responsável" (assignee) ao modelo de tarefa.
- Controle de qualidade: testes automatizados (pytest) e linting (ruff) via GitHub Actions.

## Metodologia
- Kanban no GitHub Projects (colunas: A Fazer, Em Progresso, Concluído).
- Simulação de iterações Scrum (Sprint 1: CRUD básico; Sprint 2: CI; Sprint 3: mudança de escopo).

## Como executar
```bash
pip install pytest ruff
pytest
ruff check .
