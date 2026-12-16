import pytest

from task_manager import TaskManager


def test_create_task_valid():
    tm = TaskManager()
    task = tm.create_task("Entregar carga", "Urgente", status="todo", priority="high")
    assert task.id == 1
    assert task.title == "Entregar carga"
    assert task.status == "todo"
    assert task.priority == "high"


def test_create_task_empty_title():
    tm = TaskManager()
    with pytest.raises(ValueError):
        tm.create_task("   ")


def test_create_task_invalid_priority():
    tm = TaskManager()
    with pytest.raises(ValueError):
        tm.create_task("Tarefa", priority="urgentissimo")


def test_update_and_delete_task():
    tm = TaskManager()
    task = tm.create_task("Tarefa 1")
    tm.update_task(task.id, status="done")
    assert tm.get_task(task.id).status == "done"
    tm.delete_task(task.id)
    assert tm.get_task(task.id) is None


def test_task_assignee():
    tm = TaskManager()
    task = tm.create_task("Revisar rota", assignee="João")
    assert task.assignee == "João"
    tm.update_task(task.id, assignee="Maria")
    assert tm.get_task(task.id).assignee == "Maria"