from django.contrib import admin
from .models import Employee

admin.site.register(Employee)
list_display = (
    'employee_id',
    'first_name',
    'last_name',
    'user',
    'department',
    'designation',
    'status'
)