from rest_framework import serializers
from django.contrib.auth.models import User
from django.db.models import Sum
from .models import Category, Transaction, Budget


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'icon', 'color', 'category_type']


class TransactionSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source='category', read_only=True)

    class Meta:
        model = Transaction
        fields = [
            'id', 'category', 'category_detail', 'amount',
            'description', 'transaction_type', 'date',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['created_at', 'updated_at']


class BudgetSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source='category', read_only=True)
    spent = serializers.SerializerMethodField()

    class Meta:
        model = Budget
        fields = ['id', 'category', 'category_detail', 'amount', 'month', 'year', 'spent']

    def get_spent(self, obj):
        """Calculate how much has been spent in this category for the budget period."""
        total = Transaction.objects.filter(
            user=obj.user,
            category=obj.category,
            transaction_type='expense',
            date__month=obj.month,
            date__year=obj.year,
        ).aggregate(total=Sum('amount'))['total']
        return float(total or 0)


class DashboardSerializer(serializers.Serializer):
    """Serializer for dashboard summary stats."""
    total_income = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_expenses = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_savings = serializers.DecimalField(max_digits=12, decimal_places=2)
    monthly_data = serializers.ListField()
    category_breakdown = serializers.ListField()
    recent_transactions = TransactionSerializer(many=True)
