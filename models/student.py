from peewee import Model, CharField, IntegerField
from .db import db

class Student(Model):
    name = CharField()
    grade = IntegerField()

    class Meta:
        database = db