from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .serializers import LoginSerializer
from .models import BitacoraAcceso


def obtener_ip(request):
    """Extrae la IP real del cliente."""
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', '0.0.0.0')


class LoginView(APIView):
    permission_classes = [AllowAny]  # no requiere token para hacer login

    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        ci         = serializer.validated_data['ci']
        contrasena = serializer.validated_data['contrasena']
        ip         = obtener_ip(request)

        usuario = authenticate(request, ci=ci, password=contrasena)

        if usuario is None:
            # Login fallido
            BitacoraAcceso.objects.create(
                tipo_evento = 'LOGIN_FALLIDO',
                idusuario   = ci,
                ip          = ip,
                descripcion = 'Credenciales incorrectas',
                exitoso     = False,
            )
            return Response(
                {'error': 'CI o contraseña incorrectos'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(usuario)

        BitacoraAcceso.objects.create(
            tipo_evento = 'LOGIN',
            idusuario   = usuario.ci,
            ip          = ip,
            descripcion = 'Inicio de sesión exitoso',
            exitoso     = True,
        )

        return Response({
            'access':  str(refresh.access_token),
            'refresh': str(refresh),
            'usuario': {
                'ci':      usuario.ci,
                'nombre':  usuario.nombre,
                'apellido': usuario.apellido,
            }
        }, status=status.HTTP_200_OK)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]  # token valido

    def post(self, request):
        ip = obtener_ip(request)

        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()  # invalida el token

            BitacoraAcceso.objects.create(
                tipo_evento = 'LOGOUT',
                idusuario   = request.user.ci,
                ip          = ip,
                descripcion = 'Cierre de sesión',
                exitoso     = True,
            )

            return Response({'mensaje': 'Sesión cerrada correctamente'}, status=status.HTTP_200_OK)

        except Exception:
            return Response({'error': 'Token inválido'}, status=status.HTTP_400_BAD_REQUEST)