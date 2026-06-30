from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from accounts.decorators import allowed_roles
from .models import Employee
from .forms import EmployeeForm
# from django.core.paginator import Paginator



@login_required
@allowed_roles(['Admin', 'HR'])
def employee_list(request):
    query = request.GET.get('q')

    employees = Employee.objects.all().order_by('-id')

    if query:
        employees = employees.filter(
            Q(employee_id__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query)
        )

    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(
        is_active=True
    ).count()
    inactive_employees = Employee.objects.filter(
        is_active=False
    ).count()

    context = {
        'employees': employees,
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
    }

    return render(
        request,
        'employee/employee_list.html',
        context
    )


@login_required
@allowed_roles
def add_employee(request):
    form = EmployeeForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            'Employee added successfully.'
        )

        return redirect('employee_list')

    context = {
        'form': form
    }

    return render(
        request,
        'employee/add_employee.html',
        context
    )

@login_required
@allowed_roles
def employee_detail(request, pk):
    employee = get_object_or_404(Employee,pk=pk)
    

    context = {
        'employee': employee
    }

    return render(
        request,
        'employee/employee_detail.html',
        context
    )


@login_required
@allowed_roles
def edit_employee(request, pk):
    employee = get_object_or_404(
        Employee,
        pk=pk
    )

    form = EmployeeForm(
        request.POST or None,
        request.FILES or None,
        instance=employee
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            'Employee updated successfully.'
        )

        return redirect('employee_list')

    context = {
        'form': form,
        'employee': employee
    }

    return render(
        request,
        'employee/edit_employee.html',
        context
    )


@login_required
@allowed_roles
def delete_employee(request, pk):
    employee = get_object_or_404(
        Employee,
        pk=pk
    )

    if request.method == 'POST':
        employee.delete()

        messages.success(
            request,
            'Employee deleted successfully.'
        )

        return redirect('employee_list')

    context = {
        'employee': employee
    }

    return render(
        request,
        'employee/delete_employee.html',
        context
    )