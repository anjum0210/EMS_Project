from django.urls import path
from . import views

urlpatterns = [
    path('',views.employee_list,name='employee_list'),

    path('add/',views.add_employee,name='add_employee'),

    path('view/<int:pk>/',views.employee_detail,name='employee_detail'),

    path('edit/<int:pk>/',views.edit_employee,name='edit_employee'),

    path( 'delete/<int:pk>/', views.delete_employee, name='delete_employee' ),

    path("employee/profile/", views.employee_profile, name="employee_profile"),

#employee can apply for leaves and see list of leaves    
    path("employee/my-leaves/", views.my_leaves, name="my_leaves"),
    path("employee/apply-leave/", views.apply_leave, name="apply_leave"),

#employee can edit and delete leaves if status= pending
    path("employee/edit-leave/<int:pk>/", views.edit_leave, name="edit_leave"),
    path("employee/delete-leave/<int:pk>/", views.delete_leave, name="delete_leave"),
    path('api/employee/', views.employee_list, name='employee-list'),
    path('api/employee/<int:pk>/',views.employee_detail,name='employee-detail'),

]
    
