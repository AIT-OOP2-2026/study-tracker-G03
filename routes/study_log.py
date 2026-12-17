from flask import Blueprint, render_template, request, redirect, url_for
from peewee import fn
from models import StudyLog, Student, Subject
from datetime import date

# Blueprintの作成
study_log_bp = Blueprint('study_log', __name__, url_prefix='/study_logs')

MAX_DAILY_MINUTES = 1440


def _validate_study_log(student_id_raw, subject_id_raw, minutes_raw, studied_at_raw, exclude_log_id=None):
    # 学生の存在確認
    try:
        student_id = int(student_id_raw)
        student = Student.get_or_none(Student.id == student_id)
    except (TypeError, ValueError):
        student = None
    if not student:
        return None, None, None, None, '有効な学生を選択してください。'

    # 科目の存在確認
    try:
        subject_id = int(subject_id_raw)
        subject = Subject.get_or_none(Subject.id == subject_id)
    except (TypeError, ValueError):
        subject = None
    if not subject:
        return None, None, None, None, '有効な科目を選択してください。'

    # 学習時間の確認（1以上の整数）
    try:
        minutes = int(minutes_raw)
    except (TypeError, ValueError):
        minutes = None
    if minutes is None or minutes < 1:
        return None, None, None, None, '学習時間は1以上の整数で入力してください。'

    # 学習日の変換・未来日チェック
    if not studied_at_raw:
        return None, None, None, None, '学習日を入力してください。'
    try:
        studied_at = date.fromisoformat(studied_at_raw)
    except ValueError:
        return None, None, None, None, '学習日の形式が正しくありません。'

    if studied_at > date.today():
        return None, None, None, None, '学習日は今日以前の日付を選択してください。'

    # 同じ学生・同じ学習日の合計学習時間が1440分を超えていないか確認
    query = StudyLog.select(fn.COALESCE(fn.SUM(StudyLog.minutes), 0)).where(
        (StudyLog.student == student) & (StudyLog.studied_at == studied_at)
    )
    if exclude_log_id is not None:
        query = query.where(StudyLog.id != exclude_log_id)

    existing_total = query.scalar() or 0
    if existing_total + minutes > MAX_DAILY_MINUTES:
        remaining = max(MAX_DAILY_MINUTES - existing_total, 0)
        return (
            None,
            None,
            None,
            None,
            f'1日の合計学習時間は1440分（24時間）までです（登録済み：{existing_total}分、残り登録可能：{remaining}分）。',
        )

    return student, subject, minutes, studied_at, None


@study_log_bp.route('/')
def list():
    study_logs = StudyLog.select()
    return render_template('study_log_list.html', title='学習記録一覧', items=study_logs)


@study_log_bp.route('/add', methods=['GET', 'POST'])
def add():
    students = Student.select()
    subjects = Subject.select()
    today_str = date.today().strftime('%Y-%m-%d')

    if request.method == 'POST':
        student_id_raw = request.form.get('student_id', '')
        subject_id_raw = request.form.get('subject_id', '')
        minutes_raw = request.form.get('minutes', '')
        studied_at_raw = request.form.get('studied_at', '')

        student, subject, minutes, studied_at, error = _validate_study_log(
            student_id_raw, subject_id_raw, minutes_raw, studied_at_raw
        )

        if error:
            return render_template(
                'study_log_add.html',
                students=students,
                subjects=subjects,
                error=error,
                student_id=student_id_raw,
                subject_id=subject_id_raw,
                minutes=minutes_raw,
                studied_at=studied_at_raw,
                today=today_str,
            )

        StudyLog.create(
            student=student,
            subject=subject,
            minutes=minutes,
            studied_at=studied_at,
        )
        return redirect(url_for('study_log.list'))

    return render_template(
        'study_log_add.html',
        students=students,
        subjects=subjects,
        today=today_str,
    )


@study_log_bp.route('/edit/<int:study_log_id>', methods=['GET', 'POST'])
def edit(study_log_id):
    study_log = StudyLog.get_or_none(StudyLog.id == study_log_id)
    if not study_log:
        return redirect(url_for('study_log.list'))

    students = Student.select()
    subjects = Subject.select()
    today_str = date.today().strftime('%Y-%m-%d')

    if request.method == 'POST':
        student_id_raw = request.form.get('student_id', '')
        subject_id_raw = request.form.get('subject_id', '')
        minutes_raw = request.form.get('minutes', '')
        studied_at_raw = request.form.get('studied_at', '')

        student, subject, minutes, studied_at, error = _validate_study_log(
            student_id_raw,
            subject_id_raw,
            minutes_raw,
            studied_at_raw,
            exclude_log_id=study_log.id,
        )

        if error:
            return render_template(
                'study_log_edit.html',
                study_log=study_log,
                students=students,
                subjects=subjects,
                error=error,
                student_id=student_id_raw,
                subject_id=subject_id_raw,
                minutes=minutes_raw,
                studied_at=studied_at_raw,
                today=today_str,
            )

        study_log.student = student
        study_log.subject = subject
        study_log.minutes = minutes
        study_log.studied_at = studied_at
        study_log.save()
        return redirect(url_for('study_log.list'))

    return render_template(
        'study_log_edit.html',
        study_log=study_log,
        students=students,
        subjects=subjects,
        student_id=str(study_log.student.id),
        subject_id=str(study_log.subject.id),
        minutes=study_log.minutes,
        studied_at=study_log.studied_at.strftime('%Y-%m-%d') if study_log.studied_at else '',
        today=today_str,
    )


@study_log_bp.route('/delete/<int:study_log_id>', methods=['POST'])
def delete(study_log_id):
    study_log = StudyLog.get_or_none(StudyLog.id == study_log_id)
    if not study_log:
        return redirect(url_for('study_log.list'))

    study_log.delete_instance()
    return redirect(url_for('study_log.list'))