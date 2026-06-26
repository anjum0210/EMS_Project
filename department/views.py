from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Department
from .forms import DepartmentForm


def department_list(request):
    departments = Department.objects.all().order_by('-id')

    context = {
        'departments': departments
    }

    return render(
        request,
        'department/department_list.html',
        context
    )


def add_department(request):
    form = DepartmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(
            request,
            'Department added successfully.'
        )
        return redirect('department_list')

    context = {
        'form': form
    }

    return render(
        request,
        'department/add_department.html',
        context
    )


def edit_department(request, pk):
    department = get_object_or_404(
        Department,
        pk=pk
    )

    form = DepartmentForm(
        request.POST or None,
        instance=department
    )

    if form.is_valid():
        form.save()
        messages.success(
            request,
            'Department updated successfully.'
        )
        return redirect('department_list')

    context = {
        'form': form,
        'department': department
    }

    return render(
        request,
        'department/edit_department.html',
        context
    )


def delete_department(request, pk):
    department = get_object_or_404(
        Department,
        pk=pk
    )

    if request.method == 'POST':
        department.delete()
        messages.success(
            request,
            'Department deleted successfully.'
        )
        return redirect('department_list')

    context = {
        'department': department
    }

    return render(
        request,
        'department/delete_department.html',
        context
    )