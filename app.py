# We import the `Flask` and `jsonify` classes from the Flask library.
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS


# We create a Flask application by initializing the `app` object.
app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'postgresql+psycopg://postgres:postgres@localhost/school'
)

db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    age = db.Column(db.Integer)
    grade = db.Column(db.String(1))


# We define a route `/students` that responds to GET requests.
@app.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    student_list = [
        {
            'id': student.id, 
            'first_name': student.first_name, 
            'last_name': student.last_name, 
            'age': student.age, 
            'grade': student.grade
            }
        for student in students
    ]
    return jsonify(student_list)


class Teacher(db.Model):
    __tablename__ = 'teachers'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    age = db.Column(db.Integer)

@app.route('/teachers', methods=['GET'])
def get_teachers():
    teachers = Teacher.query.all()
    teacher_list = [
        {
            'id': teacher.id,
            'first_name': teacher.first_name,
            'last_name': teacher.last_name,
            'age': teacher.age
        }
        for teacher in teachers
    ]
    return jsonify(teacher_list)


class Subject(db.Model):
    __tablename__ = 'subjects'

    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(50))

@app.route('/subjects', methods=['GET'])
def get_subjects():
    subjects = Subject.query.all()
    subject_list = [
        {
            'id': subject.id,
            'subject': subject.subject
        }
        for subject in subjects
    ]
    return jsonify(subject_list)









if __name__ == '__main__':
    app.run(debug=True, port=8000) # Flask tries to run on port 5000 by default but it's sometimes occupied by a different function. Let's tell flask to utilize port 8000 instead