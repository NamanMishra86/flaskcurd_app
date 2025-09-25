from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"


db = SQLAlchemy(app)
app.app_context().push()


class Employee(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    department_name = db.Column(db.String(100), nullable=False)
    contact_number = db.Column(db.String(50), nullable=False)
    

    def __repr__(self):
        return f"{self.sno} - {self.name}"


@app.route("/", methods=["GET", "POST"])
def hello_world():
    if request.method == "POST":
        print("Done")
        # print(request.form["name"])
        name = request.form["name"]
        email = request.form["email"]
        department_name = request.form["department_name"]
        contact_number = request.form["contact_number"]
        employee = Employee(
            name=name,
            email=email,
            department_name=department_name,
            contact_number=contact_number,
        )
        db.session.add(employee)
        db.session.commit()
    allemployee = Employee.query.all()
    return render_template("index.html", allemployee=allemployee)


@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.filter_by(sno=sno).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/")


@app.route("/update/<int:sno>", methods=["Get", "POST"])
def update(sno):
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        department_name = request.form["department_name"]
        contact_number = request.form["contact_number"]
        employee = Employee.query.filter_by(sno=sno).first()

        employee.name = name
        employee.email = email
        employee.department_name = department_name
        employee.contact_number = contact_number
        db.session.add(employee)
        db.session.commit()
        return redirect("/")
    employee = Employee.query.filter_by(sno=sno).first()
    return render_template("update.html", employee=employee)


if __name__ == "__main__":
    app.run(debug=True)

