import json
from django.shortcuts import render, redirect
from django.http.response import Http404
from django.urls import reverse
from .models import Product
from django.http.response import JsonResponse
from django.http.request import HttpRequest
from django.views.decorators.http import require_GET,require_POST,require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.http import Http404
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

@csrf_exempt
@require_http_methods(["GET","POST"])
def product_list(request:HttpRequest):
    # def product_list(request: HttpRequest):
    data = temp_data[:]

    if request.method == "POST":
        json_data = json.loads(request.body)

        last_item = temp_data[-1]
        new_item = {
            "id": last_item["id"] + 1,
            "name": json_data["name"],
            "price": json_data["price"],
            "stock": json_data["stock"],
        }

        temp_data.append(new_item)

        return JsonResponse(
            {
                "message": "Product created!",
                "status_code": 201,
                "data": new_item,
            }
        )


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
        raise Http404(f"Products with ID '{pk}' was not found")
        # return  redirect("products:list")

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

@require_GET
def product_search(request: HttpRequest):
    query = request.GET.get("q")

    if not query:
        raise("Please provide a query")

    q = query.strip()
    try:
        data = next((x for x in temp_data if x["name"].casefold() == q.casefold()))
    except Exception:
        raise Http404(f"{q} does not exist")

    return render(
        request,
        "products/product_details.html",
        {"data": data},
    )