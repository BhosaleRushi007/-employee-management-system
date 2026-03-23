from app import create_app
from app.models import db, Employee, Task

app = create_app()

with app.app_context():
    db.session.add(Employee(name="John", department="IT", status="Active"))
    db.session.add(Employee(name="Alice", department="HR", status="On Leave"))
    db.session.add(Employee(name="Bob", department="Sales", status="Remote"))
    db.session.add(Task(title="Prepare Report", status="Pending"))
    db.session.add(Task(title="Fix Bug", status="Completed"))
    db.session.commit()
    print("DATA INSERTED")