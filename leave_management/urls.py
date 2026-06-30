from django.urls import path
from . import views

urlpatterns = [
    # ----------------------
    # DASHBOARD
    # ----------------------
    path('dashboard/', views.leave_dashboard, name='leave_dashboard'),

    # ----------------------
    # LEAVE TYPE
    # ----------------------
    path('leave-types/', views.leave_type_list, name='leave_type_list'),
    path('leave-types/add/', views.add_leave_type, name='add_leave_type'),
    path('leave-types/edit/<int:pk>/', views.edit_leave_type, name='edit_leave_type'),
    path('leave-types/delete/<int:pk>/', views.delete_leave_type, name='delete_leave_type'),

    # ----------------------
    # LEAVES
    # ----------------------
    path('leaves/', views.leave_list, name='leave_list'),
    path('leaves/add/', views.add_leave, name='add_leave'),
    path('leaves/edit/<int:pk>/', views.edit_leave, name='edit_leave'),
    path('leaves/delete/<int:pk>/', views.delete_leave, name='delete_leave'),
]