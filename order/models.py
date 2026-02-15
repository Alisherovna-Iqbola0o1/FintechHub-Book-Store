from django.db import models
from user.models import User
from cart.models import Cart
# Create your models here.

class OrderStatus(models.TextChoices):
    IN_PROGRES = 'In Progres', "Hali Jarayonda"
    DELIVERING = "Delivering", "Yetkazib berilmoqda..."
    DELIVERED = "Delivered", "Yetkazib berilgan"
    CANCELLED_BY_CUSTOMER = "Cancelled by Customer", "Xaridor tomonidan Bekor qilingan"
    CANCELLED_BY_SELLER = "Cancelled by Seller", "Sotuvchi tomonidan Bekor qilingan"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    order_status = models.CharField(max_length=100, choices=OrderStatus, default=OrderStatus.IN_PROGRES)

    def __str__(self):
        return f"Order {self.id} - by: {self.user} | order: {self.order_status}"