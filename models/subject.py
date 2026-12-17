"""科目名と分類を保存するモデル。"""
from peewee import Model, CharField
from .db import db


class Subject(Model):
    """学習記録から参照する科目。"""
    name = CharField()
    category = CharField()

    class Meta:
        database = db
