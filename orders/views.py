from decimal import Decimal
from django.db import transaction
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from cart.models import CartItem
from .models import Order, OrderItem
from .serializers import OrderSerializer
from .tasks import send_order_confirmation
from .pdf import render_order_pdf

class IsAdminOrOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_staff or obj.user_id == request.user.id

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Order.objects.prefetch_related("items__product").filter(user=self.request.user)
        if self.request.user.is_staff:
            qs = Order.objects.prefetch_related("items__product").all()
        return qs

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        # Create order from current user's cart
        user = request.user
        items = list(CartItem.objects.select_related("product").filter(user=user))
        if not items:
            return Response({"detail": "Cart is empty."}, status=400)

        total = Decimal("0.00")
        order = Order.objects.create(user=user, status="PENDING", total_amount=0)

        for it in items:
            price = it.product.price
            OrderItem.objects.create(
                order=order, product=it.product, quantity=it.quantity, price_at_purchase=price
            )
            total += price * it.quantity

        order.total_amount = total
        # ---- mock payment success ----
        order.payment_id = f"MOCKPAY-{order.id}"
        order.status = "PAID"
        order.save()

        # clear cart
        CartItem.objects.filter(user=user).delete()

        # send email via Celery
        send_order_confirmation.delay(order.id)

        ser = self.get_serializer(order)
        return Response(ser.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["get"], permission_classes=[permissions.IsAuthenticated, IsAdminOrOwner])
    def receipt(self, request, pk=None):
        order = self.get_object()
        return render_order_pdf(order)

    @action(detail=True, methods=["patch"], permission_classes=[permissions.IsAdminUser])
    def set_status(self, request, pk=None):
        order = self.get_object()
        status_val = request.data.get("status")
        if status_val not in dict(Order.STATUS_CHOICES):
            return Response({"detail": "Invalid status"}, status=400)
        order.status = status_val
        order.save()
        return Response(OrderSerializer(order).data)
