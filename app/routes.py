from flask import Blueprint, render_template, request, redirect
from .models import Employee
from . import db

main = Blueprint('main', __name__)


@main.route("/")
def home():

    search = request.args.get("search")
    page = request.args.get("page", 1, type=int)

    if search:
        employees = Employee.query.filter(
            (Employee.name.contains(search)) |
            (Employee.department.contains(search)) |
            (Employee.email.contains(search))
        ).paginate(page=page, per_page=5)

    else:
        employees = Employee.query.paginate(page=page, per_page=5)

    return render_template("index.html", employees=employees)


@main.route("/add", methods=["POST"])
def add_employee():

    name = request.form["name"]
    email = request.form["email"]
    department = request.form["department"]
    salary = request.form["salary"]

    new_employee = Employee(
        name=name,
        email=email,
        department=department,
        salary=float(salary)
    )

    db.session.add(new_employee)
    db.session.commit()

    return redirect("/")


@main.route("/edit/<int:id>")
def edit_employee(id):

    employee = Employee.query.get_or_404(id)

    return render_template("edit.html", employee=employee)


@main.route("/update/<int:id>", methods=["POST"])
def update_employee(id):

    employee = Employee.query.get_or_404(id)

    employee.name = request.form["name"]
    employee.email = request.form["email"]
    employee.department = request.form["department"]
    employee.salary = float(request.form["salary"])

    db.session.commit()

    return redirect("/")


@main.route("/delete/<int:id>")
def delete_employee(id):

    employee = Employee.query.get_or_404(id)

    db.session.delete(employee)
    db.session.commit()

    return redirect("/") 