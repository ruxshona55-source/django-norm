from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.product_list, name='product_list'),
    path('detail/<int:pk>/', views.product_detail, name='product_detail'),
    path('create-form/', views.product_create_form, name='product_create_form'),
    path('create/', views.product_create, name='product_create'),
    path('update/<int:pk>/', views.product_update, name='product_update'),
    path('update-form/<int:pk>/', views.product_update_form, name='product_update_form'),
    path('delete/<int:pk>/', views.product_delete, name='product_delete'),
    path('published/<int:pk>/', views.product_published, name='product_published'),
]
