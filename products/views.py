from django.shortcuts import render
from django.http.response import Http404
from django.urls import reverse
from .models import Product
# Create your views here.


temp_data =[
    { "id":1, "name":"pen", "price":23.45, "stock":34 },
    { "id":2, "name":"pencil", "price":23.45, "stock":3 },
    { "id":3, "name":"Bottle", "price":23.45, "stock":35 },
    { "id":4, "name":"cards", "price":23.45, "stock":37},
    { "id":5, "name":"paper", "price":23.45, "stock":39 },
    { "id":6, "name":"foil", "price":23.45, "stock":3},
    { "id":7, "name":"Tape", "price":23.45, "stock":34 },
    { "id":8, "name":"Erasers", "price":23.45, "stock":34 },
    { "id":9, "name":"Ruler", "price":23.45, "stock":34 },


]

def product_list(request):
    # data = Product.objects.all()

   
    return render(
        request,
        "products/product_list.html",
        { "products":temp_data},
    )

def product_details(request, pk):
    data ={}
    url = reverse("product_details" , kwargs={"pk": 7})
    print(url)


    for i in temp_data:
        if i["id"] == pk:
            data =i
            break
    if not data:
        return Http404(f"Product with {pk} dose not exist")
    return render(
        request,
        "products/product_details.html",
        {"data":data},
    )