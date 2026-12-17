"""科目の登録・一覧・編集・削除を行う。"""
from flask import Blueprint, render_template, request, redirect, url_for
from models import Subject, StudyLog

subject_bp = Blueprint('subject', __name__, url_prefix='/subjects')
CATEGORIES = ['専門科目', '教養科目', '資格勉強']


def _validate_subject(name, category):
    """入力に問題があれば理由を、問題がなければNoneを返す。"""
    if not name:
        return '科目名を入力してください。'
    if category not in CATEGORIES:
        return '分類を選択肢から選んでください。'
    return None


@subject_bp.route('/')
def list():
    """科目一覧と削除できなかった理由を表示する。"""
    return render_template('subject_list.html', title='科目一覧',
                           items=Subject.select(), error=request.args.get('error'))


@subject_bp.route('/add', methods=['GET', 'POST'])
def add():
    """GETで登録画面を表示し、POSTで入力を確認して保存する。"""
    name = ''
    category = ''
    error = None
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        category = request.form.get('category', '')
        error = _validate_subject(name, category)
        if error is None:
            Subject.create(name=name, category=category)
            return redirect(url_for('subject.list'))
    return render_template('subject_add.html', name=name, category=category,
                           categories=CATEGORIES, error=error)


@subject_bp.route('/edit/<int:subject_id>', methods=['GET', 'POST'])
def edit(subject_id):
    """指定した科目を表示し、正しい入力だけを保存する。"""
    subject = Subject.get_or_none(Subject.id == subject_id)
    if subject is None:
        return redirect(url_for('subject.list'))
    name = subject.name
    category = subject.category
    error = None
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        category = request.form.get('category', '')
        error = _validate_subject(name, category)
        if error is None:
            subject.name = name
            subject.category = category
            subject.save()
            return redirect(url_for('subject.list'))
    return render_template('subject_edit.html', subject=subject, name=name,
                            category=category, categories=CATEGORIES, error=error)


@subject_bp.route('/delete/<int:subject_id>', methods=['POST'])
def delete(subject_id):
    """関連する学習記録がない科目だけを削除する。"""
    subject = Subject.get_or_none(Subject.id == subject_id)
    if subject is None:
        return redirect(url_for('subject.list'))
    if StudyLog.select().where(StudyLog.subject == subject).exists():
        return redirect(url_for('subject.list', error='学習記録があるため削除できません。'))
    subject.delete_instance()
    return redirect(url_for('subject.list'))
