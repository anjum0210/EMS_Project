from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Designation
from .forms import DesignationForm


def designation_list(request):
    designations = Designation.objects.all().order_by('-id')

    context = {
        'designations': designations
    }

    return render(
        request,
        'designation/designation_list.html',
        context
    )


def add_designation(request):
    form = DesignationForm(request.POST or None)

    if form.is_valid():
        form.save()

        messages.success(
            request,
            'Designation added successfully.'
        )

        return redirect('designation_list')

    context = {
        'form': form
    }

    return render(
        request,
        'designation/add_designation.html',
        context
    )


def edit_designation(request, pk):
    designation = get_object_or_404(
        Designation,
        pk=pk
    )

    form = DesignationForm(
        request.POST or None,
        instance=designation
    )

    if form.is_valid():
        form.save()

        messages.success(
            request,
            'Designation updated successfully.'
        )

        return redirect('designation_list')

    context = {
        'form': form,
        'designation': designation
    }

    return render(
        request,
        'designation/edit_designation.html',
        context
    )


def delete_designation(request, pk):
    designation = get_object_or_404(
        Designation,
        pk=pk
    )

    if request.method == 'POST':
        designation.delete()

        messages.success(
            request,
            'Designation deleted successfully.'
        )

        return redirect('designation_list')

    context = {
        'designation': designation
    }

    return render(
        request,
        'designation/delete_designation.html',
        context
    )