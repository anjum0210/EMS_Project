from django.shortcuts import render
from employee.models import Employee
from department.models import Department
from designation.models import Designation


def dashboard(request):
    total_employees = Employee.objects.count()

    active_employees = Employee.objects.filter(
        is_active=True
    ).count()

    inactive_employees = Employee.objects.filter(
        is_active=False
    ).count()

    total_departments = Department.objects.count()

    total_designations = Designation.objects.count()

    recent_employees = Employee.objects.order_by(
        '-id'
    )[:5]

    context = {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
        'total_departments': total_departments,
        'total_designations': total_designations,
        'recent_employees': recent_employees,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )