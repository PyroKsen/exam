from django.db import models
from django.conf import settings

# Create your models here.
class OrderStatus(models.Model):
    name = models.CharField(max_length = 50, unique=True, verbose_name='Статус')

    class Meta:
        verbose_name = 'Статус заказа'
        verbose_name_plural = 'Статусы заказов'
        ordering = ['name']
    
    def str(self):
        return self.name

class PickupPoint(models.Model):
    address = models.CharField(max_length = 300, unique = True, verbose_name = 'Адрес')

    class Meta:
        verbose_name = 'Пункт выдачи'
        verbose_name_plural = 'Пункты выдачи'
        ordering = ['address']

    def str(self):
        return self.name

class Order(models.Model):
    order_number = models.CharField(max_length = 50, unique=True, verbose_name='Номер заказа')
    order_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата заказа')
    delivery_date = models.DateTimeField(blank=True, null=True, verbose_name='Дата получения')
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name = 'orders', verbose_name = 'Клиент')
    status = models.ForeignKey(OrderStatus, on_delete = models.PROTECT, verbose_name = 'Статус')
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.PROTECT, verbose_name = 'Пункт выдачи')

    class Meta:
        verbose_name = ''
        verbose_name_plural = ''
        ordering = ['order_date', '-id']
    
    def str(self):
        return self.name