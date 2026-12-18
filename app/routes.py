from flask import Blueprint, redirect, render_template, request, url_for
from .repositories import TaskRepository

bp = Blueprint("tasks", __name__)
repo = TaskRepository()


@bp.route("/", methods=["GET"])
def index():
    repo.init_table()
    tasks = repo.list_tasks()
    return render_template("index.html", tasks=tasks)


@bp.route("/tasks", methods=["POST"])
def create():
    title = (request.form.get("title") or "").strip()
    if title:
        repo.create_task(title)
    return redirect(url_for("tasks.index"))


@bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle(task_id):
    repo.toggle_task(task_id)
    return redirect(url_for("tasks.index"))


@bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete(task_id):
    repo.delete_task(task_id)
    return redirect(url_for("tasks.index"))
