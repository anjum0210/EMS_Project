from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from .forms import UserCreateForm, UserUpdateForm
from .decorators import allowed_roles


def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "accounts/login.html"
    )


@login_required
def logout_view(request):
    logout(request)
    return redirect("accounts:login")


@login_required
@allowed_roles(['Admin'])

def user_list(request):

    users = User.objects.all().order_by("username")

    return render(
        request,
        "accounts/user_list.html",
        {
            "users": users
        }
    )


@login_required
@allowed_roles(['Admin'])
def add_user(request):

    form = UserCreateForm(request.POST or None)
    if form.is_valid():

        form.save()

        messages.success(
            request,
            "User created successfully."
        )

        return redirect("user_list")

    return render(
        request,
        "accounts/add_user.html",
        {
            "form": form
        }
    )

@login_required
@allowed_roles(['Admin'])
def edit_user(request, pk):

    user = get_object_or_404(
        User,
        pk=pk
    )

    form = UserUpdateForm(request.POST or None, instance=user)

    if form.is_valid():

        form.save()

        messages.success(request,"User updated successfully."
        )

        return redirect("user_list")

    return render(request,"accounts/edit_user.html",
        {
            "form": form,
            "user": user
        }
    )


@login_required
@allowed_roles(['Admin'])
def delete_user(request, pk):

    user = get_object_or_404(
        User,
        pk=pk
    )

    if request.method == "POST":

        user.delete()

        messages.success( request,"User deleted successfully."
        )

        return redirect("user_list")

    return render(request,"accounts/delete_user.html",
        {
            "user": user
        }
    )