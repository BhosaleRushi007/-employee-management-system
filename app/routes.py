from flask import Blueprint, render_template
from .models import Employee, Task

main = Blueprint('main', __name__)

@main.route('/')
def dashboard():

    employees = Employee.query.all()

    total_employees = len(employees)

    departments = len(set([e.department for e in employees]))

    on_leave = len([e for e in employees if e.status == "On Leave"])

    pending_tasks = Task.query.filter_by(status="Pending").count()

    active = len([e for e in employees if e.status == "Active"])
    leave = len([e for e in employees if e.status == "On Leave"])
    remote = len([e for e in employees if e.status == "Remote"])

    return render_template(
        "index.html",
        total_employees=total_employees,
        departments=departments,
        on_leave=on_leave,
        pending_tasks=pending_tasks,
        active=active,
        leave=leave,
        remote=remote
    )