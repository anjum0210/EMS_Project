from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard,name='dashboard' ),

path('hr/profile/',  views.hr_profile,  name='hr_profile'),
]