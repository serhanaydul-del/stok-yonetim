from django import forms

from .models import Category, Product, Sale


class ProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="Kategori seçin",
        label="Kategori",
        widget=forms.Select(
            attrs={
                "class": "form-select",
                "id": "category-select",
            }
        ),
    )

    new_category = forms.CharField(
        required=False,
        label="Yeni kategori",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Yeni kategori adını girin",
            }
        ),
    )

    class Meta:
        model = Product

        fields = [
            "name",
            "category",
            "new_category",
            "stock",
            "purchase_price",
            "sale_price",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ürün adını girin",
                }
            ),
            "stock": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 0,
                }
            ),
            "purchase_price": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": 0,
                }
            ),
            "sale_price": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": 0,
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        category = cleaned_data.get("category")
        new_category = cleaned_data.get("new_category")

        if new_category:
            new_category = new_category.strip()
            cleaned_data["new_category"] = new_category

        if not category and not new_category:
            raise forms.ValidationError(
                "Bir kategori seçin veya yeni kategori oluşturun."
            )

        purchase_price = cleaned_data.get("purchase_price")
        sale_price = cleaned_data.get("sale_price")

        if (
            purchase_price is not None
            and sale_price is not None
            and sale_price < purchase_price
        ):
            self.add_error(
                "sale_price",
                "Satış fiyatı alış fiyatından düşük olamaz.",
            )

        return cleaned_data


class SaleForm(forms.ModelForm):

    class Meta:
        model = Sale

        fields = [
            "product",
            "quantity",
        ]

        widgets = {
            "product": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                    "placeholder": "Satış miktarı",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["product"].queryset = Product.objects.filter(
            is_active=True,
            stock__gt=0,
        )