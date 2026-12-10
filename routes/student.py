from flask import Blueprint, render_template, request, redirect, url_for
from models import Student

# Blueprintの作成
student_bp = Blueprint('student', __name__, url_prefix='/students')


@student_bp.route('/')
def list():
    
    # データ取得
    students = Student.select()

    return render_template('student_list.html', title='学生一覧', items=students)


@student_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    if request.method == 'POST':
        name = request.form['name']
        grade = request.form['grade']
        Student.create(name=name, grade=grade)
        return redirect(url_for('student.list'))
    
    return render_template('student_add.html')


@student_bp.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit(student_id):
    student = Student.get_or_none(Student.id == student_id)
    if not student:
        return redirect(url_for('student.list'))

    if request.method == 'POST':
        student.name = request.form['name']
        student.grade = request.form['grade']
        student.save()
        return redirect(url_for('student.list'))

    return render_template('student_edit.html', student=student)