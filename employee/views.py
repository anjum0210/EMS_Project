from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.decorators import api_view,  permission_classes
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmployeeSerializer
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from accounts.decorators import allowed_roles
from .models import Employee
from .forms import EmployeeForm
from leave_management .models import Leave
from .forms import LeaveForm
from rest_framework.permissions import AllowAny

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
        'employee_management/employee_list.html',
        context
    )


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([AllowAny])
def employee_detail(request, pk):

    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'PATCH':
        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':
        employee.delete()
        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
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
def employee_api_detail(request, pk):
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
@allowed_roles(['admin', 'hr'])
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




@login_required
def employee_profile(request):

    employee = Employee.objects.get(user=request.user)

    context = {
        "employee": employee
    }

    return render(request, "employee/profile.html", context)




@login_required
def apply_leave(request):

    employee = Employee.objects.get(user=request.user)  # 👈 IMPORTANT

    if request.method == "POST":
        form = LeaveForm(request.POST)

        if form.is_valid():
            leave = form.save(commit=False)

            leave.employee = employee   # ✅ FIX HERE
          
            leave.save()

            return redirect('my_leaves')

    else:
        form = LeaveForm()

    return render(request, "employee/leave_apply.html", {"form": form})


    
@login_required
def my_leaves(request):

    employee = Employee.objects.get(user=request.user)

    leaves = Leave.objects.filter(
        employee=employee
    ).order_by('-applied_on')

    return render(
        request,
        "employee/my_leaves.html",
        {
            "leaves": leaves
        }
    )


@login_required
def edit_leave(request, pk):

    employee = get_object_or_404(Employee, user=request.user)

    leave = get_object_or_404(
        Leave,
        pk=pk,
        employee=employee
    )

    if leave.status != "Pending":
        messages.error(
            request,
            "Only pending leave requests can be edited."
        )
        return redirect("my_leaves")

    form = LeaveForm(
        request.POST or None,
        instance=leave
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            "Leave updated successfully."
        )

        return redirect("my_leaves")

    context = {
        "form": form,
        "leave": leave
    }

    return render(
        request,
        "employee/edit_leave.html",
        context
    )

 
@login_required
def delete_leave(request, pk):

    employee = get_object_or_404(Employee, user=request.user)

    leave = get_object_or_404(
        Leave,
        pk=pk,
        employee=employee
    )

    if leave.status != "Pending":
        messages.error(
            request,
            "Only pending leave requests can be deleted."
        )
        return redirect("my_leaves")

    if request.method == "POST":
        leave.delete()

        messages.success(
            request,
            "Leave deleted successfully."
        )

        return redirect("my_leaves")

    return render(
        request,
        "employee/delete_leave.html",
        {"leave": leave}
    )


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def employee_list(request):

    if request.method == 'GET':
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)