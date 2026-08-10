from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import AttendanceSerializer
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from employee.models import Employee
from .models import Attendance
from .forms import AttendanceForm
from django.contrib.auth.decorators import login_required
from accounts.decorators import allowed_roles



@login_required
@allowed_roles(['Admin', 'HR', 'Manager'])
def attendance_list(request):
    attendances = Attendance.objects.select_related(
        'employee'
    ).order_by('-date', '-id')

    context = {
        'attendances': attendances
    }

    return render(
        request,
        'attendance/attendance_list.html',
        context
    )


@login_required
@allowed_roles(['Admin', 'HR', 'Manager'])
def add_attendance(request):
    form = AttendanceForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Attendance added successfully.")
        return redirect("attendance_list")
    else:
        print(form.errors)   # Temporary for debugging

    return render(
        request,
        "attendance/add_attendance.html",
        {"form": form}
    )


@login_required
@allowed_roles(['Admin', 'HR', 'Manager'])
def edit_attendance(request, pk):
    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    form = AttendanceForm(
        request.POST or None,
        instance=attendance
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            'Attendance updated successfully.'
        )

        return redirect('attendance_list')

    context = {
        'form': form
    }

    return render(
        request,
        'attendance/edit_attendance.html',
        context
    )


def delete_attendance(request, pk):
    attendance = get_object_or_404(
        Attendance,
        pk=pk
    )

    if request.method == 'POST':
        attendance.delete()

        messages.success(
            request,
            'Attendance deleted successfully.'
        )

        return redirect('attendance_list')

    context = {
        'attendance': attendance
    }

    return render(
        request,
        'attendance/delete_attendance.html',
        context
    )


@login_required
def time_in(request):

    employee = Employee.objects.get(user=request.user)

    today = timezone.now().date()

    attendance, created = Attendance.objects.get_or_create(
        employee=employee,
        date=today
    )

    if attendance.check_in:
        messages.warning(
            request,
            "You have already checked in today."
        )
    else:
        attendance.check_in = timezone.localtime().time()
        attendance.status = "Present"
        attendance.save()

        messages.success(
            request,
            "Time In recorded successfully."
        )

    return redirect("dashboard")

@login_required
def time_out(request):

    employee = Employee.objects.get(user=request.user)

    today = timezone.now().date()

    attendance = Attendance.objects.filter(
        employee=employee,
        date=today
    ).first()

    if not attendance:

        messages.error(
            request,
            "Please check in first."
        )

        return redirect("dashboard")

    if attendance.check_out:

        messages.warning(
            request,
            "You have already checked out."
        )

    else:

        attendance.check_out = timezone.localtime().time()

        attendance.save()

        messages.success(
            request,
            "Time Out recorded successfully."
        )

    return redirect("dashboard")

@login_required
def my_attendance(request):

    employee = get_object_or_404(
        Employee,
        user=request.user
    )

    attendances = Attendance.objects.filter(
        employee=employee
    ).order_by('-date')

    present_days = attendances.filter(
        status='Present'
    ).count()

    late_days = attendances.filter(
        status='Late'
    ).count()

    absent_days = attendances.filter(
        status='Absent'
    ).count()

    context = {
        'attendances': attendances,
        'present_days': present_days,
        'late_days': late_days,
        'absent_days': absent_days,
    }

    return render(
        request,
        'attendance/em_attendance.html',
        context
    )
@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def attendance_api_list(request):

    if request.method == 'GET':
        attendances = Attendance.objects.all()
        serializer = AttendanceSerializer(attendances, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = AttendanceSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([AllowAny])
def attendance_api_detail(request, pk):

    try:
        attendance = Attendance.objects.get(pk=pk)
    except Attendance.DoesNotExist:
        return Response(
            {"error": "Attendance record not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = AttendanceSerializer(
            attendance,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'PATCH':
        serializer = AttendanceSerializer(
            attendance,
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
        attendance.delete()

        return Response(
            {"message": "Attendance deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )