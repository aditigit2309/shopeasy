from django.shortcuts import render
from .models import Product
# Create your views here.

def product_list(request):
    data = Product.objects.all()

    context ={
        "products":data,
        }

    return render(
        request,
        "/products/product_list.html",
        { "products":data},
    )