from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import LeaveType, Leave
from .forms import LeaveTypeForm, LeaveForm


# --------------------------
# DASHBOARD / HOME (optional)
# --------------------------
def leave_dashboard(request):
    leave_count = Leave.objects.count()
    leave_type_count = LeaveType.objects.count()

    context = {
        'leave_count': leave_count,
        'leave_type_count': leave_type_count,
    }
    return render(request, 'leaves/dashboard.html', context)


# --------------------------
# LEAVE TYPE VIEWS
# --------------------------
def leave_type_list(request):
    types = LeaveType.objects.all()
    return render(request, 'leaves/leave_type_list.html', {'types': types})


def add_leave_type(request):
    if request.method == 'POST':
        form = LeaveTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Leave type added successfully")
            return redirect('leave_type_list')
    else:
        form = LeaveTypeForm()

    return render(request, 'leaves/leave_type_form.html', {'form': form})


def edit_leave_type(request, pk):
    leave_type = get_object_or_404(LeaveType, pk=pk)
    form = LeaveTypeForm(request.POST or None, instance=leave_type)

    if form.is_valid():
        form.save()
        messages.success(request, "Leave type updated successfully")
        return redirect('leave_type_list')

    return render(request, 'leaves/leave_type_form.html', {'form': form})


def delete_leave_type(request, pk):
    leave_type = get_object_or_404(LeaveType, pk=pk)
    leave_type.delete()
    messages.success(request, "Leave type deleted successfully")
    return redirect('leave_type_list')


# --------------------------
# LEAVE VIEWS
# --------------------------
def leave_list(request):
    leaves = Leave.objects.select_related('leave_type').all()
    return render(request, 'leaves/leave_list.html', {'leaves': leaves})


def add_leave(request):
    if request.method == 'POST':
        form = LeaveForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Leave applied successfully")
            return redirect('leave_list')
    else:
        form = LeaveForm()

    return render(request, 'leaves/leave_form.html', {'form': form})


def edit_leave(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    form = LeaveForm(request.POST or None, instance=leave)

    if form.is_valid():
        form.save()
        messages.success(request, "Leave updated successfully")
        return redirect('leave_list')

    return render(request, 'leaves/leave_form.html', {'form': form})


def delete_leave(request, pk):
    leave = get_object_or_404(Leave, pk=pk)
    leave.delete()
    messages.success(request, "Leave deleted successfully")
    return redirect('leave_list')