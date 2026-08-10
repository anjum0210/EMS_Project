from django.shortcuts import redirect
from functools import wraps


def allowed_roles(roles=None):
    if roles is None:
        roles = []

    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            # superuser bypass
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            # group check
            user_groups = request.user.groups.values_list('name', flat=True)

            if any(role in user_groups for role in roles):
                return view_func(request, *args, **kwargs)

            return redirect("dashboard")

        return wrapper

    return decorator