from django.shortcuts import render
from .models import Profile
from authentication.models import CustomUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from product.models import Product
from sales.models import Sales
from django.utils import timezone
from datetime import timedelta


class MyProfile(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        user = request.user
        profile = Profile.objects.get(user=user)
        ten_days_ago = timezone.now().date() - timedelta(days=10)
        last_10_days_sales = Sales.objects.filter(user=user, created_at__date__gte=ten_days_ago)
        total_revenue = 0
        total_cost = 0
        for sale in last_10_days_sales:
            total_revenue += sale.quantity * sale.product_id.sell_price
            total_cost += sale.quantity * sale.product_id.buy_price

        return Response({
            "name": profile.name,
            "total_revenue_last_10_days": total_revenue,
            "total_cost_last_10_days": total_cost
        })
        
