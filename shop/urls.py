from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('login', views.user_login, name='login'),
    path('Logout/',views.logout_page,name='logout'),
    path('register/', views.register, name='register'),

    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path('add-product/', views.add_product, name='add_product'),
    path('Owner_deshboard',views.owner_dashboard,name='owner_dashboard'),

    path('customer/', views.customer_dashboard, name='customer_dashboard'),
    path('add_to_cart/', views.add_to_cart, name='add_to_cart'),

    path('collections',views.collections,name='collections'),
    path('collections/<str:name>',views.collectionsview,name='collections'),
    path('collections/<str:cname>/<str:pname>',views.product_details,name='product_details'),

    path('cart/', views.cart_page, name='cart'),
    path('remove_cart/<int:product_id>/', views.remove_cart, name='remove_cart'),
]