from functools import wraps
from django.core.exceptions import PermissionDenied


def allowed_roles(allowed_roles=[]):

    def decorator(view_func):

        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            if not request.user.is_authenticated:
                raise PermissionDenied

            user_groups = request.user.groups.values_list(
                'name',
                flat=True
            )

            if any(role in user_groups for role in allowed_roles):
                return view_func(request, *args, **kwargs)

            raise PermissionDenied

        return wrapper

    return decorator