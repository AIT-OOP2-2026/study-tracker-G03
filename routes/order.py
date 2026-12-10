from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, Student, Product
from datetime import datetime

# Blueprintの作成
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='注文一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        student_id = request.form['student_id']
        product_id = request.form['product_id']
        order_date = datetime.now()
        Order.create(student=student_id, product=product_id, order_date=order_date)
        return redirect(url_for('order.list'))
    
    students = Student.select()
    products = Product.select()
    return render_template('order_add.html', students=students, products=products)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        order.student = request.form['student_id']
        order.product = request.form['product_id']
        order.save()
        return redirect(url_for('order.list'))

    students = Student.select()
    products = Product.select()
    return render_template('order_edit.html', order=order, students=students, products=products)
