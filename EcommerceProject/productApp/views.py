

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import CategoryModel, ProductModel, OrderModel, CustomUserModel
from .forms import ProductForm, OrderForm
from .decorators import admin_required, seller_required, customer_required



def registerPage(req):
    if req.method == "POST":
        FullName=req.POST.get("FullName")
        UserName=req.POST.get("UserName")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        ConfirmPassword=req.POST.get("ConfirmPassword")
        UserType=req.POST.get("UserType")

        exist_user=CustomUserModel.objects.filter(username=UserName).exists()

        if exist_user:
            messages.warning(req, "User Already Exist")
            return redirect("registerPage")
        if Password == ConfirmPassword:
            CustomUserModel.objects.create_user(
                full_name=FullName,
                username=UserName,
                email=Email,
                password=Password,
                role=UserType
            )
            messages.success(req, "Account Create Success")
            return redirect("loginPage")

    return render(req, 'register.html')


def loginPage(req):
    if req.method == "POST":
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")

        users=authenticate(req, username=UserName,password=Password)

        if users:
            login(req, users)
            messages.success(req, "Login Success")
            return redirect("dashboard")
        
        else:
            messages.error(req, "Invalid Username or Password")


    return render(req, 'login.html')

def Logout(req):
    logout(req)
    messages.success(req, "Logout Success")
    return redirect("loginPage")


@login_required
def dashboard(request):

    context = {}

    if request.user.role == "Seller":
        total_products = ProductModel.objects.filter(
            seller=request.user
        ).count()

        total_orders = OrderModel.objects.filter(
            product__seller=request.user
        ).count()

        total_revenue = sum(
            order.total_price for order in
            OrderModel.objects.filter(product__seller=request.user)
        )

        context.update({
            "total_products": total_products,
            "total_orders": total_orders,
            "total_revenue": total_revenue
        })

    return render(request, "dashboard.html", context)



@login_required
@admin_required
def category_list(request):
    categories = CategoryModel.objects.all()
    return render(request, "category/category_list.html", {"categories": categories})


@login_required
@admin_required
def create_category(request):
    if request.method == "POST":
        name = request.POST.get("category_name")
        desc = request.POST.get("description")

        if not name:
            messages.error(request, "Category name required!")
            return redirect("create_category")

        CategoryModel.objects.create(
            category_name=name,
            description=desc
        )
        messages.success(request, "Category Created Successfully")
        return redirect("category_list")

    return render(request, "category/create_category.html")


@login_required
@seller_required
def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, "Product Created Successfully")
            return redirect("seller_products")
    else:
        form = ProductForm()

    return render(request, "product/create_product.html", {"form": form})


# Seller Product List
@login_required
@seller_required
def seller_products(request):
    products = ProductModel.objects.filter(seller=request.user)
    return render(request, "product/seller_products.html", {"products": products})




@login_required
@seller_required
def edit_product(request, product_id):
    product = get_object_or_404(ProductModel, id=product_id, seller=request.user)

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product Updated")
            return redirect("seller_products")
    else:
        form = ProductForm(instance=product)

    return render(request, "product/create_product.html", {"form": form})


@login_required
@seller_required
def delete_product(request, product_id):
    product = get_object_or_404(ProductModel, id=product_id, seller=request.user)
    product.delete()
    messages.success(request, "Product Deleted")
    return redirect("seller_products")


# Product List (For Customer)

@login_required
def product_list(request):
    products = ProductModel.objects.all()
    return render(request, "product/product_list.html", {"products": products})



# Place Order



@login_required
@customer_required
def place_order(request, product_id):
    product = get_object_or_404(ProductModel, id=product_id)

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data["quantity"]

            if quantity > product.stock_quantity:
                messages.error(request, "Not enough stock available!")
                return redirect("product_list")

            order = form.save(commit=False)
            order.customer = request.user
            order.product = product
            order.save()

            product.stock_quantity -= quantity
            product.save()

            messages.success(request, "Order Placed Successfully")
            return redirect("my_orders")
    else:
        form = OrderForm()

    return render(request, "place_order.html", {"form": form, "product": product})


# Customer Order List

@login_required
@customer_required
def my_orders(request):
    orders = OrderModel.objects.filter(customer=request.user)
    return render(request, "order/my_orders.html", {"orders": orders})



# SELLER — View Product Orders

@login_required
@seller_required
def product_orders(request):
    orders = OrderModel.objects.filter(product__seller=request.user)
    return render(request, "order/product_orders.html", {"orders": orders})


# Change Order Status 

@login_required
@seller_required
def change_order_status(request, order_id):

    order = get_object_or_404(
        OrderModel,
        id=order_id,
        product__seller=request.user   # 🔐 Security added
    )

    status = request.POST.get("status")

    if status in ["Confirmed", "Cancelled"]:
        order.order_status = status
        order.save()
        messages.success(request, "Order Status Updated")

    return redirect("product_orders")
