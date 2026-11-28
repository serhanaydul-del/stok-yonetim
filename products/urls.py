from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("urunler/", views.product_list, name="product_list"),
    path("urunler/yeni/", views.product_create, name="product_create"),
    path("urunler/<int:pk>/duzenle/", views.product_update, name="product_update"),
    path("urunler/<int:pk>/sil/", views.product_delete, name="product_delete"),
    path("urunler/arsiv/", views.product_archive, name="product_archive"),

    path("satislar/", views.sale_list, name="sale_list"),
    path("satislar/yeni/", views.sale_create, name="sale_create"),

    path(
        "api/product/<int:pk>/",
        views.product_info,
        name="product_info",
    ),
]