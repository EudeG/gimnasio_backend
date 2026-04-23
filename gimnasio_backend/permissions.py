from rest_framework.permissions import BasePermission
from perfiles.models import Perfil


class EsAdmin(BasePermission):
    """Solo usuarios con rol Admin (id=1) pueden acceder."""
    def has_permission(self, request, view):
        try:
            return Perfil.objects.filter(
                idusuario=request.user.ci,
                idrol_id=1,
                estado='activo'
            ).exists()
        except Exception:
            return False