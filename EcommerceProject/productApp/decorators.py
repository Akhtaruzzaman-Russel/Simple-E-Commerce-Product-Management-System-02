from django.shortcuts import redirect


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != "Admin":
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


def seller_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != "Seller":
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


def customer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != "Customer":
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper
