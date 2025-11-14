# permissions.py
from rest_framework.permissions import BasePermission

class IsOrganizer(BasePermission):
    """
    Allows access only to users in the 'Organizer' group.
    """

    def has_permission(self, request, view):
      return request.user and request.user.is_authenticated and request.user.groups.filter(name='Organizer').exists()

    def has_object_permission(self, request, view, obj):
      return obj.organizer == request.user
