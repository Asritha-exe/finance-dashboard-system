from rest_framework.permissions import BasePermission, SAFE_METHODS


class RoleBasedAccess(BasePermission):
    read_roles = set()
    write_roles = set()

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return user.role in self.read_roles
        return user.role in self.write_roles


class IsAdmin(RoleBasedAccess):
    read_roles = {'ADMIN'}
    write_roles = {'ADMIN'}


class IsAnalystOrAdmin(RoleBasedAccess):
    read_roles = {'ADMIN', 'ANALYST'}
    write_roles = {'ADMIN', 'ANALYST'}


class RecordPermission(RoleBasedAccess):
    read_roles = {'ADMIN', 'ANALYST', 'VIEWER'}
    write_roles = {'ADMIN'}
