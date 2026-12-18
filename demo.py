"""
Script de demonstração do sistema TechFlow Solutions.
Mostra na prática o funcionamento do CRUD de tarefas, filtros e gestão de mudanças.
"""

from task_manager import TaskManager


def imprimir_tarefas(titulo, tarefas):
    print(f"\n=== {titulo} ===")
    if not tarefas:
        print("(nenhuma tarefa)")
        return
    for t in tarefas:
        print(
            f"[{t.id}] {t.title} | status={t.status} | "
            f"prioridade={t.priority} | responsável={t.assignee or '-'}"
        )


def main():
    tm = TaskManager()

    print(">>> 1. CRIANDO TAREFAS")
    t1 = tm.create_task(
        "Entregar carga urgente",
        "Cliente XPTO - prazo hoje",
        status="todo",
        priority="high",
        assignee="João",
    )
    t2 = tm.create_task(
        "Revisar rota de entrega",
        "Rota sul",
        status="doing",
        priority="medium",
        assignee="Maria",
    )
    t3 = tm.create_task(
        "Atualizar cadastro de motoristas",
        "Documentação pendente",
        status="done",
        priority="low",
        assignee="Carlos",
    )
    print(f"Criada: {t1.to_dict()}")
    print(f"Criada: {t2.to_dict()}")
    print(f"Criada: {t3.to_dict()}")

    imprimir_tarefas("2. LISTA COMPLETA", tm.list_tasks())

    print("\n>>> 3. FILTROS")
    imprimir_tarefas(
        "Tarefas com status 'todo'",
        [t for t in tm.list_tasks() if t.status == "todo"],
    )
    imprimir_tarefas(
        "Tarefas com prioridade 'high'",
        [t for t in tm.list_tasks() if t.priority == "high"],
    )
    imprimir_tarefas(
        "Tarefas do responsável 'Maria'",
        [t for t in tm.list_tasks() if t.assignee == "Maria"],
    )

    print("\n>>> 4. ATUALIZANDO TAREFA")
    tm.update_task(t1.id, status="doing", assignee="Maria")
    print("Após atualização:", tm.get_task(t1.id).to_dict())

    print("\n>>> 5. CONCLUINDO TAREFA")
    tm.update_task(t1.id, status="done")
    print("Após conclusão:", tm.get_task(t1.id).to_dict())

    print("\n>>> 6. VALIDAÇÕES (ERROS ESPERADOS)")
    try:
        tm.create_task("   ")
    except ValueError as e:
        print(f"Erro esperado (título vazio): {e}")

    try:
        tm.create_task("Tarefa inválida", priority="urgentíssimo")
    except ValueError as e:
        print(f"Erro esperado (prioridade inválida): {e}")

    print("\n>>> 7. REMOVENDO TAREFA")
    tm.delete_task(t3.id)
    imprimir_tarefas("Lista após remoção", tm.list_tasks())

    print("\n>>> FIM DA DEMONSTRAÇÃO")


if __name__ == "__main__":
    main()