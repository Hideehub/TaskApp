from flask import Blueprint, render_template, redirect, request
from datetime import datetime
from . import db
from .models import Task
from flask_login import login_required, current_user

main = Blueprint("main", __name__)


@main.route('/')
@login_required
def home():
    search = request.args.get("search")
    filter_type = request.args.get("filter")

    query = Task.query.filter_by(user_id=current_user.id)

    if filter_type == "done":
        query = query.filter_by(done=True)
    elif filter_type == "pending":
        query = query.filter_by(done=False)

    if search:
        query = query.filter(Task.name.contains(search))

    tasks = query.order_by(Task.created_at.desc()).all()

    return render_template("index.html", tasks=tasks)


@main.route("/add", methods=["POST"])
@login_required
def add_task():
    name = request.form.get("task")
    description = request.form.get("description")
    due_date = request.form.get("due_date")

    if name:
        new_task = Task(
            name=name,
            description=description,
            due_date=datetime.strptime(due_date, "%Y-%m-%d") if due_date else None,
            user_id=current_user.id
        )
        db.session.add(new_task)
        db.session.commit()

    return redirect("/")


@main.route("/delete/<int:task_id>", methods=["POST"])
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return "Unauthorized", 403

    db.session.delete(task)
    db.session.commit()
    return redirect("/")


@main.route("/toggle/<int:task_id>", methods=["POST"])
@login_required
def toggle_task(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return "Unauthorized", 403

    task.done = not task.done
    db.session.commit()
    return redirect("/")


@main.route("/edit/<int:task_id>", methods=["GET", "POST"])
@login_required
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return "Unauthorized", 403

    if request.method == "POST":
        task.name = request.form.get("task")
        task.description = request.form.get("description")

        due_date = request.form.get("due_date")
        task.due_date = datetime.strptime(due_date, "%Y-%m-%d") if due_date else None

        db.session.commit()
        return redirect("/")

    return render_template("edit.html", task=task)