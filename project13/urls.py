from django.urls import path
from . import views

urlpatterns = [
     path('search-products/',views.search_products,name='search-products'),
     path('expensive-products/',views.expensive_products,name='expensive-products'),
     path('cheap-products/',views.cheap_products,name='cheap-products'),
     path('price-range/',views.products_price_range,name='price-range'),
     path('category-products/',views.products_in_categories,name='category-products'),

]