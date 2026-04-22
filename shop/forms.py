from django import forms
from .models import Category, Product, Review, Person


# ================= CATEGORY FORM =================
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']


# ================= PRODUCT FORM =================
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'name', 'description', 'price']


# ================= REVIEW FORM =================
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['comment', 'rating']


# ================= PERSON FORM =================
class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['name', 'email', 'phone']