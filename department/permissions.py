from rest_framework.permissions import BasePermission

class IsAdminUserOnly(BasePermission):
    
    def has_permission(self, request, view):

        return request.user.is_superuser
    
class IsAdminOrHR(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_superuser
            or request.user.groups.filter(
                name='HR'
            ).exists()
        )