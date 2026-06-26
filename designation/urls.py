from django.urls import path
from . import views

urlpatterns = [
    path('', views.designation_list, name='designation_list'),
    path('add/', views.add_designation, name='add_designation'),
    path('edit/<int:pk>/', views.edit_designation, name='edit_designation'),
    path('delete/<int:pk>/', views.delete_designation, name='delete_designation'),
]