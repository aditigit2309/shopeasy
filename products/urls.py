from django.urls import path
from .import views

app_name ="products"
urlpatterns=[
    # http://localhost:8000/products/
    path("",views.product_list, name="list"),
    # path=("<int:id>",products_details,name="products_details")
    path("<int:pk>/", views.product_details, name="details"),
    path("api/<int:pk>" , views.product_json, name = "json"),
    path("search/", views.product_search, name="search")
]

