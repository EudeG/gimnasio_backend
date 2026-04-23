from rest_framework import serializers
from .models import Rol
from perfiles.models import Perfil


class RolSerializer(serializers.ModelSerializer):
    """roles disponibles en el sistema."""
    class Meta:
        model  = Rol
        fields = ['id', 'tipo', 'descripcion']


class PerfilSerializer(serializers.ModelSerializer):
    """perfil/rol asignado a un usuario."""
    rol  = RolSerializer(source='idrol',    read_only=True)
    usuario_ci = serializers.IntegerField(source='idusuario_id', read_only=True)

    class Meta:
        model  = Perfil
        fields = ['id', 'usuario_ci', 'rol', 'fechaasignacion', 'estado']


class AsignarRolSerializer(serializers.Serializer):
    idrol = serializers.IntegerField()
    idadm = serializers.IntegerField(required=False, allow_null=True)