from .student import student_bp
from .product import product_bp
from .order import order_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  product_bp,
  order_bp
]
