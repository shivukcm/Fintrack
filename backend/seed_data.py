"""Seed script to create a demo user and sample transactions."""
import os
import sys
import django
from decimal import Decimal
from datetime import date, timedelta
import random

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fintrack_backend.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from django.contrib.auth.models import User
from api.models import Category, Transaction, Budget

def seed():
    # Create demo user
    user, created = User.objects.get_or_create(
        username='demo',
        defaults={
            'email': 'demo@fintrack.dev',
            'first_name': 'Demo',
            'last_name': 'User',
        }
    )
    if created:
        user.set_password('demo1234')
        user.save()
        print("✅ Created demo user (username: demo, password: demo1234)")
    else:
        print("ℹ️  Demo user already exists")

    # Create categories
    expense_cats = [
        {'name': 'Food & Dining', 'icon': '🍔', 'color': '#f97316', 'category_type': 'expense'},
        {'name': 'Transport', 'icon': '🚗', 'color': '#3b82f6', 'category_type': 'expense'},
        {'name': 'Shopping', 'icon': '🛍️', 'color': '#ec4899', 'category_type': 'expense'},
        {'name': 'Entertainment', 'icon': '🎮', 'color': '#8b5cf6', 'category_type': 'expense'},
        {'name': 'Bills & Utilities', 'icon': '💡', 'color': '#eab308', 'category_type': 'expense'},
        {'name': 'Health', 'icon': '🏥', 'color': '#10b981', 'category_type': 'expense'},
        {'name': 'Education', 'icon': '📚', 'color': '#6366f1', 'category_type': 'expense'},
        {'name': 'Other', 'icon': '📦', 'color': '#64748b', 'category_type': 'expense'},
    ]
    income_cats = [
        {'name': 'Salary', 'icon': '💰', 'color': '#22c55e', 'category_type': 'income'},
        {'name': 'Freelance', 'icon': '💼', 'color': '#14b8a6', 'category_type': 'income'},
        {'name': 'Investment', 'icon': '📈', 'color': '#06b6d4', 'category_type': 'income'},
        {'name': 'Gift', 'icon': '🎁', 'color': '#f43f5e', 'category_type': 'income'},
    ]

    categories = {}
    for cat_data in expense_cats + income_cats:
        cat, _ = Category.objects.get_or_create(
            name=cat_data['name'], user=user,
            defaults=cat_data,
        )
        categories[cat.name] = cat

    print(f"✅ Created/verified {len(categories)} categories")

    # Create sample transactions for the last 6 months
    if Transaction.objects.filter(user=user).count() > 0:
        print("ℹ️  Transactions already exist, skipping")
        return

    today = date.today()
    expense_descriptions = {
        'Food & Dining': ['Lunch at restaurant', 'Grocery shopping', 'Coffee', 'Dinner delivery', 'Snacks'],
        'Transport': ['Uber ride', 'Fuel', 'Metro card recharge', 'Bus ticket', 'Parking fee'],
        'Shopping': ['New shoes', 'Clothes', 'Phone case', 'Home decor', 'Electronics'],
        'Entertainment': ['Movie tickets', 'Netflix subscription', 'Gaming', 'Concert ticket', 'Books'],
        'Bills & Utilities': ['Electricity bill', 'Internet bill', 'Phone bill', 'Water bill', 'Gas bill'],
        'Health': ['Medicine', 'Doctor visit', 'Gym membership', 'Health checkup', 'Supplements'],
        'Education': ['Course fee', 'Books', 'Udemy course', 'Workshop fee', 'Study materials'],
        'Other': ['Gift for friend', 'Donation', 'Miscellaneous', 'Pet supplies', 'House repair'],
    }

    for month_offset in range(6):
        target_month = today.month - month_offset
        target_year = today.year
        if target_month <= 0:
            target_month += 12
            target_year -= 1

        # Add salary income
        Transaction.objects.create(
            user=user,
            category=categories['Salary'],
            amount=Decimal('75000.00'),
            description='Monthly salary',
            transaction_type='income',
            date=date(target_year, target_month, 1),
        )

        # Add occasional freelance income
        if random.random() > 0.4:
            Transaction.objects.create(
                user=user,
                category=categories['Freelance'],
                amount=Decimal(str(random.randint(5000, 20000))),
                description='Freelance project',
                transaction_type='income',
                date=date(target_year, target_month, random.randint(5, 25)),
            )

        # Add expenses (8-15 per month)
        num_expenses = random.randint(8, 15)
        for _ in range(num_expenses):
            cat_name = random.choice(list(expense_descriptions.keys()))
            desc = random.choice(expense_descriptions[cat_name])
            amount = Decimal(str(random.randint(100, 8000)))
            day = random.randint(1, min(28, 28))  # Keep within valid days

            Transaction.objects.create(
                user=user,
                category=categories[cat_name],
                amount=amount,
                description=desc,
                transaction_type='expense',
                date=date(target_year, target_month, day),
            )

    print(f"✅ Created sample transactions for 6 months")

    # Create budgets for current month
    current_month = today.month
    current_year = today.year
    budget_amounts = {
        'Food & Dining': 8000,
        'Transport': 3000,
        'Shopping': 5000,
        'Entertainment': 2000,
        'Bills & Utilities': 6000,
        'Health': 3000,
        'Education': 4000,
    }
    for cat_name, amount in budget_amounts.items():
        Budget.objects.get_or_create(
            user=user,
            category=categories[cat_name],
            month=current_month,
            year=current_year,
            defaults={'amount': Decimal(str(amount))},
        )
    print(f"✅ Created budgets for {current_month}/{current_year}")

    # Create auth token
    from rest_framework.authtoken.models import Token
    token, _ = Token.objects.get_or_create(user=user)
    print(f"✅ Auth token: {token.key}")


if __name__ == '__main__':
    seed()
