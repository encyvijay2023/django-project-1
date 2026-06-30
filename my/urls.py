from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('category/<int:id>/', views.category, name='category'),
    path('add/', views.add_product, name='add_product'),
    path('delete/<int:id>/', views.delete_product, name='delete_product'),
    path('update/<int:id>/', views.update_product, name='update_product'),
    path('purchase/', views.purchase, name='purchase'),
]