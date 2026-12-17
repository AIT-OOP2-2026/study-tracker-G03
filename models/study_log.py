"""学生・科目・学習時間・学習日を保存するモデル。"""
from peewee import Model, ForeignKeyField, IntegerField, DateField
from .db import db
from .student import Student
from .subject import Subject


class StudyLog(Model):
    """学習日は時刻を含まない日付として保存する。"""
    student = ForeignKeyField(Student, backref='study_logs')
    subject = ForeignKeyField(Subject, backref='study_logs')
    minutes = IntegerField()
    studied_at = DateField()

    class Meta:
        database = db