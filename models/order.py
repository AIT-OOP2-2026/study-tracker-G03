from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .student import Student
from .product import Product

class Order(Model):
    student = ForeignKeyField(Student, backref='orders')
    product = ForeignKeyField(Product, backref='orders')
    order_date = DateTimeField()

    class Meta:
        database = db
