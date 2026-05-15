from django.urls import path
from .models import Category,Products
from . import views

urlpatterns = [
    path('',views.products,name='products'),
    path('categories/',views.categories,name='categories'),
    path('create_product/',views.create_product,name='create_product'),
    path('create_category/',views.create_category,name='create_category'),
    path('update_product/<int:id>',views.update_product,name='update_product'),
    path('update_category/<int:id>',views.update_category,name='update_category'),
    path('delete_product/<int:id>',views.delete_product,name='delete_product'),
    path('delete_category/<int:id>',views.delete_category,name='delete_category')
]
