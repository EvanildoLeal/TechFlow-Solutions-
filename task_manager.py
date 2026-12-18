"""
Módulo principal do sistema de gerenciamento de tarefas ágil.
Implementa o modelo de Tarefa e as operações CRUD.
Inclui o campo 'assignee' (responsável) adicionado na mudança de escopo.
"""

VALID_STATUS = {"todo", "doing", "done"}
VALID_PRIORITIES = {"low", "medium", "high"}


class Task:
    """Representa uma tarefa no sistema."""

    def __init__(self, task_id, title, description, status, priority, assignee=""):
        if not title or not title.strip():
            raise ValueError("O título da tarefa é obrigatório.")
        if status not in VALID_STATUS:
            raise ValueError(f"Status inválido: {status}")
        if priority not in VALID_PRIORITIES:
            raise ValueError(f"Prioridade inválida: {priority}")

        self.id = task_id
        self.title = title.strip()
        self.description = description or ""
        self.status = status
        self.priority = priority
        self.assignee = assignee or ""

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "assignee": self.assignee,
        }


class TaskManager:
    """Gerencia a coleção de tarefas em memória (CRUD)."""

    def __init__(self):
        self.tasks = {}
        self._next_id = 1

    def create_task(self, title, description="", status="todo", priority="medium", assignee=""):
        task = Task(self._next_id, title, description, status, priority, assignee)
        self.tasks[task.id] = task
        self._next_id += 1
        return task

    def list_tasks(self):
        return list(self.tasks.values())

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def update_task(self, task_id, **kwargs):
        task = self.get_task(task_id)
        if not task:
            raise KeyError("Tarefa não encontrada.")
        if "title" in kwargs:
            if not kwargs["title"] or not kwargs["title"].strip():
                raise ValueError("O título da tarefa é obrigatório.")
            task.title = kwargs["title"].strip()
        if "description" in kwargs:
            task.description = kwargs["description"] or ""
        if "status" in kwargs:
            if kwargs["status"] not in VALID_STATUS:
                raise ValueError(f"Status inválido: {kwargs['status']}")
            task.status = kwargs["status"]
        if "priority" in kwargs:
            if kwargs["priority"] not in VALID_PRIORITIES:
                raise ValueError(f"Prioridade inválida: {kwargs['priority']}")
            task.priority = kwargs["priority"]
        if "assignee" in kwargs:
            task.assignee = kwargs["assignee"] or ""
        return task

    def delete_task(self, task_id):
        if task_id not in self.tasks:
            raise KeyError("Tarefa não encontrada.")
        return self.tasks.pop(task_id)