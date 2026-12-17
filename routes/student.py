from flask import Blueprint, render_template, request, redirect, url_for
from models import Student, StudyLog

# Blueprintの作成
student_bp = Blueprint('student', __name__, url_prefix='/students')

# 学年の入力エラー
ERROR_GRADE = '学年は1〜4年を選択してください。'

def _parse_grade(grade_raw):
    try:
        grade = int(grade_raw)
    except (TypeError, ValueError):
        return None
    if not (1 <= grade <= 4):
        return None
    return grade

@student_bp.route('/')
def list():
    
    # データ取得
    students = Student.select()

    return render_template('student_list.html', title='学生一覧', items=students, error=request.args.get('error'))


@student_bp.route('/add', methods=['GET', 'POST'])
def add():
    
    if request.method == 'POST':
        name = request.form['name']
        grade_raw = request.form['grade']
        grade = _parse_grade(grade_raw)

        if grade is None:
            return render_template(
                'student_add.html',
                error=ERROR_GRADE,
                name=name,
                grade=grade_raw,
            )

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

#削除機能追加
@student_bp.route('/delete/<int:student_id>', methods=['POST'])
def delete(student_id):
    student = Student.get_or_none(Student.id == student_id)
    if not student:
        return redirect(url_for('student.list'))

    # この学生を参照する学習記録がある場合は削除しない
    if StudyLog.select().where(StudyLog.student == student).exists():
        return redirect(url_for('student.list', error='学習記録があるため削除できません。'))

    student.delete_instance()
    return redirect(url_for('student.list'))
