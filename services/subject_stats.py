from datetime import datetime


def _get_current_month_range(now: datetime | None = None):
    current = now or datetime.now()
    start_of_month = current.replace(
        day=1, hour=0, minute=0, second=0, microsecond=0
    )
    if start_of_month.month == 12:
        next_month = start_of_month.replace(year=start_of_month.year + 1, month=1)
    else:
        next_month = start_of_month.replace(month=start_of_month.month + 1)
    period = start_of_month.strftime("%Y-%m")
    return period, start_of_month, next_month


def get_subject_stats() -> dict:
    from models.study_log import StudyLog
    from models.subject import Subject

    period, start_of_month, next_month = _get_current_month_range()

    subjects = list(Subject.select().order_by(Subject.id.asc()))
    subject_minutes_map = {subject.id: 0 for subject in subjects}

    logs = StudyLog.select().where(
        (StudyLog.studied_at >= start_of_month)
        & (StudyLog.studied_at < next_month)
    )

    record_count = 0
    for log in logs:
        record_count += 1
        subject_id = getattr(log, "subject_id", None)
        if subject_id is None and hasattr(log, "subject") and log.subject is not None:
            subject_id = log.subject.id
        if subject_id in subject_minutes_map:
            subject_minutes_map[subject_id] += int(log.minutes or 0)

    labels = [subject.name for subject in subjects]
    minutes = [subject_minutes_map[subject.id] for subject in subjects]

    return {
        "period": period,
        "labels": labels,
        "minutes": minutes,
        "record_count": record_count,
    }