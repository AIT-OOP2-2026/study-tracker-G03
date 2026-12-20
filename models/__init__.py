from peewee import SqliteDatabase
from .db import db
from .student import Student
from .product import Product
from .order import Order
from .subject import Subject
from .study_log import StudyLog

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    Student,
    Product,
    Order,
    Subject,
    StudyLog,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()
