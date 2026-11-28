from datetime import date
import json
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models.deletion import ProtectedError
from django.http import JsonResponse
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import ProductForm, SaleForm
from .models import Category, Product, Sale


def dashboard(request):
    today = date.today()

    today_sales = Sale.objects.filter(created_at__date=today)

    today_revenue = sum(
        sale.total_revenue()
        for sale in today_sales
    )

    today_profit = sum(
        sale.gross_profit()
        for sale in today_sales
    )

    last_sales = list(
    Sale.objects.select_related("product")
    .order_by("-created_at")[:10]
)

    chart_sales = last_sales[:5]
    chart_sales.reverse()

    context = {
    "today_revenue": today_revenue,
    "today_profit": today_profit,

    "total_products": Product.objects.filter(
        is_active=True
    ).count(),

    "critical_products": Product.objects.filter(
        is_active=True,
        stock__lte=5
    ).count(),

    "last_sales": last_sales,

    "chart_labels": json.dumps([
        sale.product.name
        for sale in chart_sales
    ]),

    "chart_values": json.dumps([
        float(sale.total_revenue())
        for sale in chart_sales
    ]),
}

    return render(
        request,
        "products/dashboard.html",
        context,
    )


def product_list(request):

    search = request.GET.get("q", "")

    products = Product.objects.select_related(
        "category"
    ).filter(
        is_active=True
    )

    if search:
        products = products.filter(
            name__icontains=search
        )

    paginator = Paginator(products, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "products/product_list.html",
        {
            "page_obj": page_obj,
            "search": search,
        },
    )


def product_create(request):

    if request.method == "POST":

        form = ProductForm(request.POST)

        if form.is_valid():

            product = form.save(commit=False)

            new_category = form.cleaned_data.get(
                "new_category"
            )

            if new_category:

                new_category = new_category.strip()

                category = Category.objects.filter(
                    name__iexact=new_category
                ).first()

                if category is None:
                    category = Category.objects.create(
                        name=new_category
                    )

                product.category = category

            product.save()

            messages.success(
                request,
                "Ürün başarıyla eklendi."
            )

            return redirect("product_list")

    else:
        form = ProductForm()

    return render(
        request,
        "products/product_form.html",
        {
            "form": form,
        },
    )


def product_update(request, pk):

    product = get_object_or_404(
        Product,
        pk=pk,
    )

    if request.method == "POST":

        form = ProductForm(
            request.POST,
            instance=product,
        )

        if form.is_valid():

            product = form.save(commit=False)

            new_category = form.cleaned_data.get(
                "new_category"
            )

            if new_category:

                new_category = new_category.strip()

                category = Category.objects.filter(
                    name__iexact=new_category
                ).first()

                if category is None:
                    category = Category.objects.create(
                        name=new_category
                    )

                product.category = category

            product.save()

            messages.success(
                request,
                "Ürün başarıyla güncellendi."
            )

            return redirect("product_list")

    else:

        form = ProductForm(
            instance=product,
        )

    return render(
        request,
        "products/product_form.html",
        {
            "form": form,
            "edit": True,
        },
    )


def product_delete(request, pk):

    product = get_object_or_404(
        Product,
        pk=pk,
    )

    if request.method == "POST":

        try:

            product.delete()

            messages.success(
                request,
                "Ürün başarıyla silindi."
            )

        except ProtectedError:

            product.is_active = False
            product.save(update_fields=["is_active"])

            messages.warning(
                request,
                "Ürün satışlarda kullanıldığı için arşive taşındı."
            )

        return redirect("product_list")

    return render(
        request,
        "products/product_confirm_delete.html",
        {
            "product": product,
        },
    )


def product_archive(request):

    products = Product.objects.select_related(
        "category"
    ).filter(
        is_active=False
    )

    return render(
        request,
        "products/product_archive.html",
        {
            "products": products,
        },
    )


def sale_list(request):

    sales = Sale.objects.select_related(
        "product"
    ).order_by(
        "-created_at"
    )

    return render(
        request,
        "products/sale_list.html",
        {
            "sales": sales,
        },
    )


def sale_create(request):

    if request.method == "POST":

        form = SaleForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Satış başarıyla kaydedildi."
            )

            return redirect("sale_list")

    else:

        form = SaleForm()

    return render(
        request,
        "products/sale_form.html",
        {
            "form": form,
        },
    )


def product_info(request, pk):

    product = get_object_or_404(
        Product,
        pk=pk,
        is_active=True,
    )

    return JsonResponse(
        {
            "stock": product.stock,
            "purchase_price": float(product.purchase_price),
            "sale_price": float(product.sale_price),
        }
    )