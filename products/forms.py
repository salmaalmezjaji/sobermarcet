from django import forms
from django.forms import modelformset_factory
from .models import Product


class ProductModelForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'slug', 'category', 'tags', 'price', 'discount', 'quantity', 'available', 'featured', 'image']


class SearchForm(forms.Form):
    q = forms.CharField(required=False, label='ابحث', widget=forms.TextInput(attrs={'placeholder': 'ابحث بالاسم أو الوصف', 'class': 'form-control'}))
    category = forms.CharField(required=False, widget=forms.HiddenInput())


# example of a ModelFormSet for bulk editing products
ProductFormSet = modelformset_factory(Product, form=ProductModelForm, extra=0)
