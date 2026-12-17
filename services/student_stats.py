from datetime import date
from models import Student, StudyLog


def get_student_stats():
    today = date.today()
    month_start = date(today.year, today.month, 1)
    if today.month == 12:
        next_month_start = date(today.year + 1, 1, 1)
    else:
        next_month_start = date(today.year, today.month + 1, 1)

    period = month_start.strftime('%Y-%m')

    # 当月の学習記録を取得（学生テーブルと結合）
    logs = (
        StudyLog
        .select(StudyLog, Student)
        .join(Student)
        .where(
            (StudyLog.studied_at >= month_start)
            & (StudyLog.studied_at < next_month_start)
        )
    )

    # 学生IDごとに学習時間を合計し、全学生の当月記録件数をカウント
    totals_by_student_id = {}
    names_by_student_id = {}
    record_count = 0

    for log in logs:
        record_count += 1
        student_id = log.student.id
        totals_by_student_id[student_id] = totals_by_student_id.get(student_id, 0) + log.minutes
        names_by_student_id[student_id] = log.student.name

    # 記録が0件の場合
    if record_count == 0:
        return {
            'period': period,
            'labels': [],
            'minutes': [],
            'record_count': 0,
        }

    # 合計時間の降順、同じ時間なら学生IDの昇順で並べ替えて上位3人を取得
    sorted_students = sorted(
        totals_by_student_id.items(),
        key=lambda item: (-item[1], item[0]),
    )
    top_students = sorted_students[:3]

    labels = []
    minutes = []
    for rank, (student_id, total_minutes) in enumerate(top_students, start=1):
        student_name = names_by_student_id[student_id]
        labels.append(f'{rank}位：{student_name}（ID:{student_id}）')
        minutes.append(total_minutes)

    return {
        'period': period,
        'labels': labels,
        'minutes': minutes,
        'record_count': record_count,
    }