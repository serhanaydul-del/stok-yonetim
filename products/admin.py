from django.contrib import admin

from .models import Category, Product, Sale


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "stock",
        "purchase_price",
        "sale_price",
    )

    search_fields = ("name",)
    list_filter = ("category",)
    list_per_page = 20


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = (
        "product",
        "quantity",
        "unit_purchase_price",
        "unit_sale_price",
        "total_revenue",
        "gross_profit",
        "created_at",
    )

    search_fields = ("product__name",)
    list_filter = ("created_at", "product__category")
    date_hierarchy = "created_at"
    list_per_page = 20

    readonly_fields = (
        "total_revenue",
        "total_cost",
        "gross_profit",
        "created_at",
    )


admin.site.site_header = "Zirai Bayi Yönetim Paneli"
admin.site.site_title = "Zirai Bayi"
admin.site.index_title = "Stok, Ürün ve Satış Yönetimi"