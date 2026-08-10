from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Department
from .forms import DepartmentForm
from rest_framework.decorators import api_view
from .serializers import DepartmentSerializer
from rest_framework.response import Response
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView)
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from .permissions import IsAdminUserOnly
from .permissions import IsAdminOrHR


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


@api_view(['GET', 'POST'])
def department_list_api(request):

    if request.method == 'GET':

        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


@api_view(['GET', 'PUT', 'DELETE'])
def department_detail_api(request, pk):

    try:
        department = Department.objects.get(pk=pk)

    except Department.DoesNotExist:
        return Response(
            {'error': 'Department not found'},
            status=404
        )

    if request.method == 'GET':

        serializer = DepartmentSerializer(department)

        return Response(serializer.data)

    elif request.method == 'PUT':

        serializer = DepartmentSerializer(
            department,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    elif request.method == 'DELETE':

        department.delete()

        return Response(
            {'message': 'Department deleted successfully'}
        )
    

class DepartmentListAPIView(ListCreateAPIView):
    
    queryset = Department.objects.all()

    serializer_class = DepartmentSerializer

class DepartmentDetailAPIView(
    RetrieveUpdateDestroyAPIView
):

    queryset = Department.objects.all()

    serializer_class = DepartmentSerializer



class DepartmentViewSet(ModelViewSet):
    
    queryset = Department.objects.all()

    serializer_class = DepartmentSerializer

    permission_classes = [IsAdminOrHR]