from django.urls import path
from . import views

urlpatterns = [

    # ================= HOME =================
    path('', views.home, name='home'),

    # ================= CATALOG =================
    path('catalog/', views.catalog, name='catalog'),

    # ================= PRODUCT =================
    path('product/<int:id>/', views.product_detail, name='product_detail'),

    # ================= CATEGORY PRODUCTS =================
    path('category/<int:id>/', views.category_products, name='category_products'),

    # ================= ADD CATEGORY =================
    path('add-category/', views.add_category, name='add_category'),

    # ================= ADD PRODUCT =================
    path('add-product/', views.add_product, name='add_product'),

    # ================= REVIEW =================
    path('add-review/<int:product_id>/', views.add_review, name='add_review'),

    # ================= PERSON =================
    path('persons/', views.person_list, name='person_list'),
    path('add-person/', views.add_person, name='add_person'),

    # ================= AUTH =================
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
]