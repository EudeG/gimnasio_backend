from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from gimnasio_backend.permissions import EsAdmin
from .models import Usuario
from .serializers import UsuarioSerializer, UsuarioCreateSerializer, UsuarioUpdateSerializer


class UsuarioListCreateView(APIView):
    permission_classes = [IsAuthenticated, EsAdmin]

    def get(self, request):
        """Lista todos los usuarios."""
        usuarios = Usuario.objects.all().order_by('ci')
        serializer = UsuarioSerializer(usuarios, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UsuarioCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UsuarioDetailView(APIView):
    permission_classes = [IsAuthenticated, EsAdmin]

    def get_object(self, ci):
        try:
            return Usuario.objects.get(ci=ci)
        except Usuario.DoesNotExist:
            return None

    def get(self, request, ci):
        usuario = self.get_object(ci)
        if not usuario:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UsuarioSerializer(usuario)
        return Response(serializer.data)

    def put(self, request, ci):
        usuario = self.get_object(ci)
        if not usuario:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UsuarioUpdateSerializer(usuario, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(UsuarioSerializer(usuario).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, ci):
        usuario = self.get_object(ci)
        if not usuario:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        usuario.delete()
        return Response({'mensaje': 'Usuario eliminado'}, status=status.HTTP_204_NO_CONTENT)