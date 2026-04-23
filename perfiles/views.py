from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .serializers import MiPerfilSerializer, ActualizarPerfilSerializer


class MiPerfilView(APIView):
    """El usuario ve y edita su propio perfil."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Devuelve datos del usuario autenticado."""
        serializer = MiPerfilSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        """Actualizar datos del usuario autenticado."""
        serializer = ActualizarPerfilSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(MiPerfilSerializer(request.user).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)