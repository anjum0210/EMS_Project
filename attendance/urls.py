from django.urls import path
from . import views

urlpatterns = [

    path('',views.attendance_list,name='attendance_list'),

    path('add/',views.add_attendance,name='add_attendance'),

    path( 'edit/<int:pk>/', views.edit_attendance, name='edit_attendance'),

    path('delete/<int:pk>/',views.delete_attendance,name='delete_attendance'),

     # Employee Attendance
    path('time-in/', views.time_in, name='time_in'),

    path('time-out/', views.time_out, name='time_out'),
    path( 'my-attendance/',  views.my_attendance, name='my_attendance'),
    path('api/attendance/',views.attendance_api_list, name='attendance-api-list'),

    path('api/attendance/<int:pk>/',views.attendance_api_detail,name='attendance-api-detail'),
]