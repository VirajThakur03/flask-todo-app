from flask import Flask, Blueprint, render_template, session, redirect, url_for, request, flash
from app import db
from app.models import Task

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/")
def view_tasks():
    if "user" not in session:
        return redirect(url_for("auth.login"))
    
    tasks = Task.query.all()
    return render_template("tasks.html", tasks=tasks)

@tasks_bp.route("/add", methods=["POST"])
def add_task():
    if "user" not in session:
        return redirect(url_for("auth.login"))
    
    title = request.form.get("title")
    if title:
        new_task = Task(title=title,status="pending")
        db.session.add(new_task)
        db.session.commit()
        flash("Task added successfully!","success")

    return redirect(url_for("tasks.view_tasks"))

@tasks_bp.route("/toggle/<int:task_id>",methods=["POST"])
def toggle_task(task_id):
    task = Task.query.get(task_id)
    if task:
        if task.status == "pending":
            task.status = "working"
        elif task.status == "working":
            task.status = "done"
        else:
            task.status = "pending"
        db.session.commit()
    return redirect(url_for("tasks.view_tasks"))

@tasks_bp.route("/clear", methods=["POST"])
def clear_tasks():
    Task.query.delete()
    db.session.commit()
    flash("All tasks cleared!","info")
    return redirect(url_for("tasks.view_tasks"))

@tasks_bp.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    # allow delete only if logged in
    if "user" not in session:
        return redirect(url_for("auth.login"))

    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
        flash("Task deleted.", "info")
    else:
        flash("Task not found.", "danger")

    return redirect(url_for("tasks.view_tasks"))
    