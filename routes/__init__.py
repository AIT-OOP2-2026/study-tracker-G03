from .student import student_bp
from .product import product_bp
from .order import order_bp
from .subject import subject_bp
from .study_log import study_log_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  product_bp,
  order_bp,
  subject_bp,
  study_log_bp
]
