from django.urls import path
from .import views
urlpatterns=[
    # http://localhost:8000/products/
    path("",views.product_list, name="product_list"),
    # path=("<int:id>",products_details,name="products_details")
    path("<int:pk>/", views.product_details, name="product_details")
]

