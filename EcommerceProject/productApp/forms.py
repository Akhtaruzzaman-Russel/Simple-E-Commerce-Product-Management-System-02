from django import forms
from .models import ProductModel, OrderModel


class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = ['product_name', 'product_description', 'category', 'price', 'stock_quantity', 'product_image']

                  

class OrderForm(forms.ModelForm):
    class Meta:
        model = OrderModel
        fields = ['quantity']
