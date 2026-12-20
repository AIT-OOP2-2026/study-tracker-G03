from .student import student_bp
from .subject import subject_bp
from .study_log import study_log_bp

# Blueprintをリストとしてまとめる
blueprints = [
  student_bp,
  subject_bp,
  study_log_bp
]
