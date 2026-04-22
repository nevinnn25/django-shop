from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm

from .models import Category, Product, Review, Person
from .forms import CategoryForm, ProductForm, ReviewForm, PersonForm


# ================= HOME =================
def home(request):
    categories = Category.objects.all()
    return render(request, 'shop/home.html', {'categories': categories})


# ================= CATALOG =================
def catalog(request):
    products = Product.objects.all()
    return render(request, 'shop/catalog.html', {'products': products})


# ================= PRODUCT DETAIL =================
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = product.reviews.all()

    return render(request, 'shop/product_detail.html', {
        'product': product,
        'reviews': reviews
    })


# ================= CATEGORY PRODUCTS =================
def category_products(request, id):
    category = get_object_or_404(Category, id=id)
    products = category.products.all()

    return render(request, 'shop/catalog.html', {
        'products': products,
        'category': category
    })


# ================= ADD CATEGORY =================
def add_category(request):
    form = CategoryForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Category added successfully!")
        return redirect('home')

    return render(request, 'shop/add_category.html', {'form': form})


# ================= ADD PRODUCT =================
def add_product(request):
    form = ProductForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Product added successfully!")
        return redirect('catalog')

    return render(request, 'shop/add_product.html', {'form': form})


# ================= ADD REVIEW =================
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    form = ReviewForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.save()
        messages.success(request, "Review added successfully!")
        return redirect('product_detail', id=product.id)

    return render(request, 'shop/add_review.html', {
        'form': form,
        'product': product
    })


# ================= PERSON LIST =================
def person_list(request):
    persons = Person.objects.all()
    return render(request, 'shop/person_list.html', {'persons': persons})


# ================= ADD PERSON =================
def add_person(request):
    form = PersonForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Person added successfully!")
        return redirect('person_list')

    return render(request, 'shop/add_person.html', {'form': form})


# ================= LOGIN =================
def login_view(request):
    if request.method == "POST":

        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'shop/login.html')


# ================= LOGOUT =================
def logout_view(request):
    logout(request)
    return redirect('home')


# ================= REGISTER =================
def register_view(request):
    form = UserCreationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'shop/register.html', {'form': form})