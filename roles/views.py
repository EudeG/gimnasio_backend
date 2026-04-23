from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from gimnasio_backend.permissions import EsAdmin
from .models import Rol
from perfiles.models import Perfil
from usuarios.models import Usuario
from .serializers import RolSerializer, PerfilSerializer, AsignarRolSerializer


class ListaRolesView(APIView):
    """Lista todos los roles disponibles."""
    permission_classes = [IsAuthenticated, EsAdmin]

    def get(self, request):
        roles = Rol.objects.all()
        serializer = RolSerializer(roles, many=True)
        return Response(serializer.data)


class GestionRolUsuarioView(APIView):
    """Asigna o consulta roles de un usuario."""
    permission_classes = [IsAuthenticated, EsAdmin]

    def get(self, request, ci):
        """ roles asignados a un usuario."""
        perfiles = Perfil.objects.filter(idusuario=ci)
        if not perfiles.exists():
            return Response({'error': 'Usuario sin roles asignados'}, status=status.HTTP_404_NOT_FOUND)
        serializer = PerfilSerializer(perfiles, many=True)
        return Response(serializer.data)

    def post(self, request, ci):
        """Asignar rol a un usuario."""
        serializer = AsignarRolSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            usuario = Usuario.objects.get(ci=ci)
            rol     = Rol.objects.get(id=serializer.validated_data['idrol'])
        except Usuario.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        except Rol.DoesNotExist:
            return Response({'error': 'Rol no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        # Verifica que no tenga ya ese rol activo
        if Perfil.objects.filter(idusuario=ci, idrol=rol, estado='activo').exists():
            return Response({'error': 'El usuario ya tiene ese rol activo'}, status=status.HTTP_400_BAD_REQUEST)

        perfil = Perfil.objects.create(
            idusuario       = usuario,
            idrol           = rol,
            fechaasignacion = timezone.now().date(),
            estado          = 'activo',
        )
        return Response(PerfilSerializer(perfil).data, status=status.HTTP_201_CREATED)


class CambiarEstadoRolView(APIView):
    permission_classes = [IsAuthenticated, EsAdmin]

    def put(self, request, perfil_id):
        """Cambia el estado (activo/inactivo)."""
        try:
            perfil = Perfil.objects.get(id=perfil_id)
        except Perfil.DoesNotExist:
            return Response({'error': 'Perfil no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        nuevo_estado = request.data.get('estado')
        if nuevo_estado not in ['activo', 'inactivo']:
            return Response({'error': 'Estado debe ser activo o inactivo'}, status=status.HTTP_400_BAD_REQUEST)

        perfil.estado = nuevo_estado
        perfil.save()
        return Response(PerfilSerializer(perfil).data)