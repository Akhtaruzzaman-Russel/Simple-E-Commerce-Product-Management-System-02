from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.




class CustomUserModel(AbstractUser):
    ROLES = [
        ('Admin', 'Admin'),
        ('Seller', 'Seller'),
        ('Customer', 'Customer'),
    ]

    full_name = models.CharField(max_length=100)
    role = models.CharField(max_length=50, choices=ROLES)

    def __str__(self):
        return self.username


class CategoryModel(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category_name


class ProductModel(models.Model):
    seller = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200)
    product_description = models.TextField(blank=True)
    product_image = models.ImageField(upload_to='products/')
    price = models.PositiveIntegerField()
    stock_quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name


class OrderModel(models.Model):
    STATUS = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    total_price = models.PositiveIntegerField(blank=True)
    order_status = models.CharField(max_length=50, choices=STATUS, default="Pending")
    ordered_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.product.price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"
