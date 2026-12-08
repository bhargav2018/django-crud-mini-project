from django.urls import path
from customers import views

urlpatterns = [
    path('register/', views.customer_register, name='customer_register'),
    path('customers/', views.customer_list, name='customer_list'),
    path('update/<int:id>/', views.customer_update, name='customer_update'),
    path('delete/<int:id>/', views.customer_delete, name='customer_delete'),
]