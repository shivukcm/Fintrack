from rest_framework import viewsets, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db.models import Sum, Q
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Category, Transaction, Budget
from .serializers import (
    CategorySerializer,
    TransactionSerializer,
    BudgetSerializer,
    UserSerializer,
)


# ─── Auth Views ────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
    """Register a new user and return auth token."""
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        # Create default categories for the new user
        _create_default_categories(user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data,
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
    """Authenticate user and return auth token."""
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {'error': 'Username and password are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data,
        })
    return Response(
        {'error': 'Invalid credentials.'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['POST'])
def logout_view(request):
    """Delete auth token to logout."""
    request.user.auth_token.delete()
    return Response({'message': 'Logged out successfully.'})


@api_view(['GET'])
def me_view(request):
    """Get current user info."""
    return Response(UserSerializer(request.user).data)


# ─── ViewSets ──────────────────────────────────────────────────

class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.filter(
            Q(user=self.request.user) | Q(user__isnull=True)
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer

    def get_queryset(self):
        qs = Transaction.objects.filter(user=self.request.user)
        # Optional filters
        tx_type = self.request.query_params.get('type')
        category = self.request.query_params.get('category')
        month = self.request.query_params.get('month')
        year = self.request.query_params.get('year')

        if tx_type:
            qs = qs.filter(transaction_type=tx_type)
        if category:
            qs = qs.filter(category_id=category)
        if month and year:
            qs = qs.filter(date__month=month, date__year=year)
        elif year:
            qs = qs.filter(date__year=year)

        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BudgetViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetSerializer

    def get_queryset(self):
        qs = Budget.objects.filter(user=self.request.user)
        month = self.request.query_params.get('month')
        year = self.request.query_params.get('year')
        if month:
            qs = qs.filter(month=month)
        if year:
            qs = qs.filter(year=year)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ─── Dashboard Stats ──────────────────────────────────────────

@api_view(['GET'])
def dashboard_stats(request):
    """Return aggregated dashboard statistics."""
    now = timezone.now()
    current_month = now.month
    current_year = now.year

    user_transactions = Transaction.objects.filter(user=request.user)

    # Current month totals
    month_txs = user_transactions.filter(
        date__month=current_month,
        date__year=current_year,
    )

    total_income = month_txs.filter(
        transaction_type='income'
    ).aggregate(total=Sum('amount'))['total'] or 0

    total_expenses = month_txs.filter(
        transaction_type='expense'
    ).aggregate(total=Sum('amount'))['total'] or 0

    total_savings = float(total_income) - float(total_expenses)

    # Monthly trend (last 6 months)
    monthly_data = []
    for i in range(5, -1, -1):
        dt = now - timedelta(days=30 * i)
        m, y = dt.month, dt.year
        m_income = user_transactions.filter(
            transaction_type='income', date__month=m, date__year=y
        ).aggregate(total=Sum('amount'))['total'] or 0
        m_expense = user_transactions.filter(
            transaction_type='expense', date__month=m, date__year=y
        ).aggregate(total=Sum('amount'))['total'] or 0
        month_name = dt.strftime('%b')
        monthly_data.append({
            'month': month_name,
            'income': float(m_income),
            'expenses': float(m_expense),
        })

    # Category breakdown (current month expenses)
    category_breakdown = []
    categories = Category.objects.filter(
        Q(user=request.user) | Q(user__isnull=True),
        category_type='expense',
    )
    for cat in categories:
        spent = month_txs.filter(
            category=cat, transaction_type='expense'
        ).aggregate(total=Sum('amount'))['total']
        if spent:
            category_breakdown.append({
                'name': cat.name,
                'icon': cat.icon,
                'color': cat.color,
                'value': float(spent),
            })

    # Recent transactions
    recent = user_transactions[:5]
    recent_data = TransactionSerializer(recent, many=True).data

    return Response({
        'total_income': float(total_income),
        'total_expenses': float(total_expenses),
        'total_savings': total_savings,
        'transaction_count': month_txs.count(),
        'monthly_data': monthly_data,
        'category_breakdown': category_breakdown,
        'recent_transactions': recent_data,
    })


# ─── Helpers ───────────────────────────────────────────────────

def _create_default_categories(user):
    """Create default categories for a new user."""
    defaults = [
        # Expense categories
        {'name': 'Food & Dining', 'icon': '🍔', 'color': '#f97316', 'category_type': 'expense'},
        {'name': 'Transport', 'icon': '🚗', 'color': '#3b82f6', 'category_type': 'expense'},
        {'name': 'Shopping', 'icon': '🛍️', 'color': '#ec4899', 'category_type': 'expense'},
        {'name': 'Entertainment', 'icon': '🎮', 'color': '#8b5cf6', 'category_type': 'expense'},
        {'name': 'Bills & Utilities', 'icon': '💡', 'color': '#eab308', 'category_type': 'expense'},
        {'name': 'Health', 'icon': '🏥', 'color': '#10b981', 'category_type': 'expense'},
        {'name': 'Education', 'icon': '📚', 'color': '#6366f1', 'category_type': 'expense'},
        {'name': 'Other', 'icon': '📦', 'color': '#64748b', 'category_type': 'expense'},
        # Income categories
        {'name': 'Salary', 'icon': '💰', 'color': '#22c55e', 'category_type': 'income'},
        {'name': 'Freelance', 'icon': '💼', 'color': '#14b8a6', 'category_type': 'income'},
        {'name': 'Investment', 'icon': '📈', 'color': '#06b6d4', 'category_type': 'income'},
        {'name': 'Gift', 'icon': '🎁', 'color': '#f43f5e', 'category_type': 'income'},
    ]
    for cat_data in defaults:
        Category.objects.create(user=user, **cat_data)
