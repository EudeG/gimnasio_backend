from rest_framework import serializers
from .models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    """listar y ver detalle de usuarios."""
    class Meta:
        model  = Usuario
        fields = ['ci', 'nombre', 'apellido', 'telefono', 'correo', 'fechanac', 'sexo', 'created_at']
        read_only_fields = ['created_at']


class UsuarioCreateSerializer(serializers.ModelSerializer):
    contrasena = serializers.CharField(write_only=True)

    class Meta:
        model  = Usuario
        fields = ['ci', 'nombre', 'apellido', 'telefono', 'correo', 'fechanac', 'sexo', 'contrasena']

    def create(self, validated_data):
        contrasena = validated_data.pop('contrasena')
        usuario = Usuario(**validated_data)
        usuario.set_password(contrasena)
        usuario.save()
        return usuario


class UsuarioUpdateSerializer(serializers.ModelSerializer):
    """actualizar, contraseña es opcional."""
    contrasena = serializers.CharField(write_only=True, required=False)

    class Meta:
        model  = Usuario
        fields = ['nombre', 'apellido', 'telefono', 'correo', 'fechanac', 'sexo', 'contrasena']

    def update(self, instance, validated_data):
        contrasena = validated_data.pop('contrasena', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if contrasena:
            instance.set_password(contrasena)
        instance.save()
        return instance