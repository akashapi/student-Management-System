from flask import Flask, render_template, request, redirect
from models import db, Student

app = Flask(__name__)

# 🔹 Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# 🔹 Initialize Database with Flask App
db.init_app(app)

# 🔹 Home Route with Search Functionality
@app.route("/", methods=["GET", "POST"])
def home():
    search_query = request.form.get("search")

    if search_query:
        # Case-insensitive search
        students = Student.query.filter(
            Student.name.ilike(f"%{search_query}%")
        ).all()
    else:
        students = Student.query.all()

    return render_template("index.html", students=students)

# 🔹 Add Student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name")

    if name:  # Ensure name is not empty
        new_student = Student(name=name)
        db.session.add(new_student)
        db.session.commit()

    return redirect("/")

# 🔹 Delete Student with Confirmation (handled in HTML)
@app.route("/delete/<int:id>")
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect("/")

# 🔹 Edit Student (GET to show form, POST to update)
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == "POST":
        student.name = request.form.get("name")
        db.session.commit()
        return redirect("/")

    return render_template("edit.html", student=student)

# 🔹 Create Database Tables (if not already created)
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)