from django.core.exceptions import ValidationError
from django.db import models, transaction


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Kategori Adı"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategoriler"
        ordering = ["name"]


class Product(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name="Ürün Adı"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Kategori"
    )

    stock = models.PositiveIntegerField(
        default=0,
        verbose_name="Stok Miktarı"
    )

    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Alış Fiyatı"
    )

    sale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Satış Fiyatı"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Aktif"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ürün"
        verbose_name_plural = "Ürünler"
        ordering = ["name"]


class Sale(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="sales",
        verbose_name="Ürün"
    )

    quantity = models.PositiveIntegerField(
        verbose_name="Satış Miktarı"
    )

    unit_purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        editable=False,
        verbose_name="Birim Alış Fiyatı"
    )

    unit_sale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        editable=False,
        verbose_name="Birim Satış Fiyatı"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Satış Tarihi"
    )

    def clean(self):
        super().clean()

        if self.quantity is not None and self.quantity <= 0:
            raise ValidationError({
                "quantity": "Satış miktarı sıfırdan büyük olmalıdır."
            })

        if self.pk is None and self.product_id and self.quantity is not None:
            product = Product.objects.get(pk=self.product_id)

            if self.quantity > product.stock:
                raise ValidationError({
                    "quantity": (
                        f"Yetersiz stok. Mevcut stok: "
                        f"{product.stock} adet."
                    )
                })

    def save(self, *args, **kwargs):
        is_new_sale = self.pk is None

        if not is_new_sale:
            return super().save(*args, **kwargs)

        with transaction.atomic():
            product = Product.objects.select_for_update().get(
                pk=self.product_id
            )

            if self.quantity is None or self.quantity <= 0:
                raise ValidationError(
                    "Satış miktarı sıfırdan büyük olmalıdır."
                )

            if self.quantity > product.stock:
                raise ValidationError(
                    f"Yetersiz stok. Mevcut stok: {product.stock} adet."
                )

            self.unit_purchase_price = product.purchase_price
            self.unit_sale_price = product.sale_price

            super().save(*args, **kwargs)

            product.stock -= self.quantity
            product.save(update_fields=["stock"])

    def __str__(self):
        return f"{self.product.name} - {self.quantity} adet"

    def total_revenue(self):
        if self.quantity is None or self.unit_sale_price is None:
            return 0

        return self.quantity * self.unit_sale_price

    total_revenue.short_description = "Toplam Ciro"

    def total_cost(self):
        if self.quantity is None or self.unit_purchase_price is None:
            return 0

        return self.quantity * self.unit_purchase_price

    total_cost.short_description = "Toplam Maliyet"

    def gross_profit(self):
        return self.total_revenue() - self.total_cost()

    gross_profit.short_description = "Brüt Kâr"

    class Meta:
        verbose_name = "Satış"
        verbose_name_plural = "Satışlar"
        ordering = ["-created_at"]