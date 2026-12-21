from rest_framework.permissions import BasePermission, SAFE_METHODS
from rest_framework.response import Response

class IsBoardOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return (
                obj.owner == request.user
                or obj.members.filter(id=request.user.id).exists()
            )

        return obj.owner == request.user
