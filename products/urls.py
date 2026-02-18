from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.product_list, name='product_list'),
    
    # Products
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('product/create/', views.product_create, name='product_create'),
    path('product/<int:pk>/update/', views.product_update, name='product_update'),
    path('product/<int:pk>/delete/', views.product_delete, name='product_delete'),
    
    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
    
    # AJAX endpoints
    path('api/search/', views.product_search_ajax, name='product_search_ajax'),
    path('api/price-range/', views.get_price_range, name='get_price_range'),
]