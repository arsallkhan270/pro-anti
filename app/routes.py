from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Expense
from datetime import datetime, timedelta
from sqlalchemy import func
import json

auth_bp = Blueprint('auth', __name__)
main_bp = Blueprint('main', __name__)

# ==================== AUTHENTICATION ROUTES ====================

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not username or not email or not password or not confirm_password:
            flash('All fields are required!', 'danger')
            return redirect(url_for('auth.register'))
        
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'danger')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'danger')
            return redirect(url_for('auth.register'))
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash(f'Welcome, {user.username}!', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('Invalid username or password!', 'danger')
    
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))

# ==================== MAIN ROUTES ====================

@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    expenses = Expense.query.filter_by(user_id=current_user.id).all()
    total_expense = sum(exp.amount for exp in expenses) if expenses else 0
    
    return render_template('dashboard.html', 
                         expenses=expenses, 
                         total_expense=total_expense)

@main_bp.route('/add_expense', methods=['GET', 'POST'])
@login_required
def add_expense():
    if request.method == 'POST':
        date_str = request.form.get('date')
        amount = request.form.get('amount')
        category = request.form.get('category')
        description = request.form.get('description')
        
        # Validation
        if not date_str or not amount or not category:
            flash('Date, Amount, and Category are required!', 'danger')
            return redirect(url_for('main.add_expense'))
        
        try:
            expense_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            expense_amount = float(amount)
        except (ValueError, TypeError):
            flash('Invalid date or amount format!', 'danger')
            return redirect(url_for('main.add_expense'))
        
        # Create expense
        expense = Expense(
            user_id=current_user.id,
            date=expense_date,
            amount=expense_amount,
            category=category,
            description=description
        )
        db.session.add(expense)
        db.session.commit()
        
        flash('Expense added successfully!', 'success')
        return redirect(url_for('main.dashboard'))
    
    categories = ['Food', 'Transport', 'Bills', 'Entertainment', 'Shopping', 'Health', 'Other']
    return render_template('add_expense.html', categories=categories)

@main_bp.route('/analytics')
@login_required
def analytics():
    expenses = Expense.query.filter_by(user_id=current_user.id).all()
    
    if not expenses:
        flash('No expenses to display analytics for.', 'info')
        return redirect(url_for('main.dashboard'))
    
    # Category-wise distribution
    category_data = db.session.query(
        Expense.category, 
        func.sum(Expense.amount).label('total')
    ).filter_by(user_id=current_user.id).group_by(Expense.category).all()
    
    categories = [item[0] for item in category_data]
    amounts = [float(item[1]) for item in category_data]
    
    # Monthly summary (last 6 months)
    six_months_ago = datetime.now().date() - timedelta(days=180)
    monthly_data = db.session.query(
        func.strftime('%Y-%m', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).filter(
        Expense.user_id == current_user.id,
        Expense.date >= six_months_ago
    ).group_by(func.strftime('%Y-%m', Expense.date)).all()
    
    months = [item[0] for item in monthly_data]
    monthly_amounts = [float(item[1]) for item in monthly_data]
    # Determine highest category for summary
    highest_category = None
    highest_amount = 0
    if amounts:
        try:
            max_amount = max(amounts)
            max_idx = amounts.index(max_amount)
            highest_category = categories[max_idx]
            highest_amount = max_amount
        except Exception:
            highest_category = None
            highest_amount = 0

    return render_template('analytics.html',
                         categories=categories,
                         amounts=amounts,
                         months=months,
                         monthly_amounts=monthly_amounts,
                         highest_category=highest_category,
                         highest_amount=highest_amount)
