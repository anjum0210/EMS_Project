from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Attendance
from .forms import AttendanceForm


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