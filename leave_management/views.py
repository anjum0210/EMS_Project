from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import LeaveSerializer

from .models import LeaveType, Leave
from .forms import LeaveTypeForm, LeaveForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import allowed_roles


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

    return render(
        request,
        'leave/leave_type_list.html',
        {
            'types': types
        }
    )


def add_leave_type(request):
    if request.method == 'POST':
        form = LeaveTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Leave type added successfully")
            return redirect('leave_type_list')
    else:
        form = LeaveTypeForm()

    return render(request, 'leave/add_leave_type.html', {'form': form})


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
# -------------------------


@login_required
def leave_list(request):

    # HR sees only employee leave requests
    leaves = Leave.objects.select_related(
        'leave_type',
        'employee'
    ).filter(
        employee__user__groups__name='Employee'
    ).order_by('-applied_on')

    return render(
        request,
        'leave/leave_list.html',
        {'leaves': leaves}
    )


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



@login_required
@allowed_roles(['HR'])
def approve_leave(request, pk):

    leave = get_object_or_404(Leave, pk=pk)

    leave.status = "Approved"
    leave.save()

    messages.success(request, "Leave Approved Successfully")

    return redirect('leave_list')


@login_required
@allowed_roles(['HR'])
def reject_leave(request, pk):

    leave = get_object_or_404(Leave, pk=pk)

    leave.status = "Rejected"
    leave.save()

    messages.error(request, "Leave Rejected")

    return redirect('leave_list')



@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def leave_api_list(request):

    if request.method == 'GET':
        leaves = Leave.objects.all().order_by('-applied_on')
        serializer = LeaveSerializer(leaves, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = LeaveSerializer(data=request.data)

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
def leave_api_detail(request, pk):

    try:
        leave = Leave.objects.get(pk=pk)
    except Leave.DoesNotExist:
        return Response(
            {"error": "Leave not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = LeaveSerializer(leave)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = LeaveSerializer(
            leave,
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
        serializer = LeaveSerializer(
            leave,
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
        leave.delete()

        return Response(
            {"message": "Leave deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )