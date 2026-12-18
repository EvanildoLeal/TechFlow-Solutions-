"""
Interface web simples para o TechFlow Solutions.
Permite visualizar, criar, atualizar e remover tarefas pelo navegador.
"""

from flask import Flask, redirect, render_template_string, request, url_for

from task_manager import TaskManager

app = Flask(__name__)
tm = TaskManager()

# Página principal: lista tarefas + formulário de criação
HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>TechFlow Solutions - Tarefas</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f8; margin: 0; padding: 20px; }
        h1 { color: #1f4e79; }
        .container { max-width: 900px; margin: auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
        form { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; }
        input, select, button { padding: 8px; border-radius: 4px; border: 1px solid #ccc; }
        button { background: #1f4e79; color: white; border: none; cursor: pointer; }
        button:hover { background: #163a5c; }
        table { width: 100%; border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background: #e8eef4; }
        .badge { padding: 2px 6px; border-radius: 4px; color: white; font-size: 12px; }
        .todo { background: #e0a800; }
        .doing { background: #007bff; }
        .done { background: #28a745; }
        .high { background: #dc3545; }
        .medium { background: #fd7e14; }
        .low { background: #6c757d; }
        .actions button { margin-right: 4px; padding: 4px 8px; font-size: 12px; }
        .flash { color: #dc3545; margin-bottom: 10px; }
    </style>
</head>
<body>
<div class="container">
    <h1>TechFlow Solutions - Gerenciador de Tarefas</h1>

    {% if erro %}
    <p class="flash">{{ erro }}</p>
    {% endif %}

    <form method="post" action="{{ url_for('criar') }}">
        <input type="text" name="title" placeholder="Título" required>
        <input type="text" name="description" placeholder="Descrição">
        <select name="priority">
            <option value="low">Baixa</option>
            <option value="medium" selected>Média</option>
            <option value="high">Alta</option>
        </select>
        <input type="text" name="assignee" placeholder="Responsável">
        <button type="submit">Criar tarefa</button>
    </form>

    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Título</th>
                <th>Status</th>
                <th>Prioridade</th>
                <th>Responsável</th>
                <th>Ações</th>
            </tr>
        </thead>
        <tbody>
        {% for t in tarefas %}
            <tr>
                <td>{{ t.id }}</td>
                <td>{{ t.title }}</td>
                <td><span class="badge {{ t.status }}">{{ t.status }}</span></td>
                <td><span class="badge {{ t.priority }}">{{ t.priority }}</span></td>
                <td>{{ t.assignee or '-' }}</td>
                <td class="actions">
                    <form method="post" action="{{ url_for('atualizar', task_id=t.id) }}" style="display:inline">
                        <select name="status">
                            <option value="todo" {% if t.status == 'todo' %}selected{% endif %}>Todo</option>
                            <option value="doing" {% if t.status == 'doing' %}selected{% endif %}>Doing</option>
                            <option value="done" {% if t.status == 'done' %}selected{% endif %}>Done</option>
                        </select>
                        <button type="submit">Atualizar</button>
                    </form>
                    <form method="post" action="{{ url_for('deletar', task_id=t.id) }}" style="display:inline">
                        <button type="submit" style="background:#dc3545">Deletar</button>
                    </form>
                </td>
            </tr>
        {% else %}
            <tr><td colspan="6">Nenhuma tarefa cadastrada.</td></tr>
        {% endfor %}
        </tbody>
    </table>
</div>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML, tarefas=tm.list_tasks(), erro=request.args.get("erro"))


@app.route("/criar", methods=["POST"])
def criar():
    title = request.form.get("title", "")
    description = request.form.get("description", "")
    priority = request.form.get("priority", "medium")
    assignee = request.form.get("assignee", "")
    try:
        tm.create_task(title, description, priority=priority, assignee=assignee)
    except ValueError as e:
        return redirect(url_for("index", erro=str(e)))
    return redirect(url_for("index"))


@app.route("/atualizar/<int:task_id>", methods=["POST"])
def atualizar(task_id):
    status = request.form.get("status", "todo")
    try:
        tm.update_task(task_id, status=status)
    except (KeyError, ValueError) as e:
        return redirect(url_for("index", erro=str(e)))
    return redirect(url_for("index"))


@app.route("/deletar/<int:task_id>", methods=["POST"])
def deletar(task_id):
    try:
        tm.delete_task(task_id)
    except KeyError as e:
        return redirect(url_for("index", erro=str(e)))
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)