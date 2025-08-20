from celery import shared_task
from django.core.mail import send_mail
from django.contrib.auth.models import User
from .models import Order

@shared_task
def send_order_confirmation(order_id):
    try:
        order = Order.objects.get(id=order_id)
        user = User.objects.get(id=order.user_id)
        subject = f"Order #{order.id} confirmation"
        body = f"Hi {user.username},\n\nYour order #{order.id} was placed successfully. Amount: ₹{order.total_amount}."
        send_mail(subject, body, None, [user.email or "test@example.com"])
        return f"Sent confirmation for order {order_id}"
    except Exception as e:
        return f"Failed sending confirmation for order {order_id}: {e}"
