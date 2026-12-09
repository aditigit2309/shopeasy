from django.shortcuts import render, redirect
from django.http.response import Http404
from django.urls import reverse
from .models import Product
from django.http.response import JsonResponse
from django.http.request import HttpRequest
from django.views.decorators.http import require_GET,require_POST,require_http_methods
# Create your views here.


temp_data =[
    { "id":1, "name":"pen", "price":10, "stock":34 },
    { "id":2, "name":"pencil", "price":30, "stock":3 },
    { "id":3, "name":"Bottle", "price":70, "stock":35 },
    { "id":4, "name":"cards", "price":40, "stock":37},
    { "id":5, "name":"paper", "price":23, "stock":39 },
    { "id":6, "name":"foil", "price":48, "stock":3},
    { "id":7, "name":"Tape", "price":45, "stock":34 },
    { "id":8, "name":"Erasers", "price":78, "stock":34 },
    { "id":9, "name":"Ruler", "price":23.50, "stock":34 },


]

@require_GET
def product_list(request: HttpRequest):
    data = temp_data[:]
    max_price = request.GET.get("max_price")

    if max_price:
        for  pr in temp_data:
            if pr["price"]> int(max_price):
                data.remove(pr)
        
   
    return render(
        request,
        "products/product_list.html",
        { "products": data},
    )

def product_details(request, pk):
    data ={}
    url = reverse("products:details" , kwargs={"pk": 7})
    print(url)


    for i in temp_data:
        if i["id"] == pk:
            data =i
            break
    if not data:
        return  redirect("products:list")

        return Http404(f"Product with {pk} dose not exist")
    return render(
        request,
        "products/product_details.html",
        {"data":data},
    )

def product_json(request, pk:int):
    data={}
    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        return JsonResponse({
            "error": f"Product with ID : '{pk}'dose not exist.",
            "status_code" : 404


        })
    return JsonResponse({

        "id":data["id"],
        "name":data["name"],
        "price":data["price"],
        "stock":data["stock"],
        

    })