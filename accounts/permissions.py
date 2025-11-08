from rest_framework.permissions import BasePermission

class IsOwnerOrDoctorWithAccess(BasePermission):
    def has_object_permission(self, request, view, obj):
        owner = getattr(obj, "owner", None) or getattr(obj, "user", None)
        if not owner: return False
        if request.user == owner: return True
        if request.user.role == "doctor":
            return owner.access_doctors.filter(doctor=request.user).exists()
        return False
