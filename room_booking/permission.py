from rest_framework import permissions
class isOwnerReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.methode in permissions.SAFE_METHODS:
            return True
        return obj.user==request.user
    


class isAdminReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.methode in permissions.SAFE_METHODS:
            return True
        return request.user.is_superuser
    
    def has_object_permission(self, request, view, obj):
        if request.methode in permissions.SAFE_METHODS:
            return True
        return request.user.is_superuser
    
    