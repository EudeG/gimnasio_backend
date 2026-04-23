from rest_framework import serializers
from usuarios.models import Usuario


class MiPerfilSerializer(serializers.ModelSerializer):
    """visualizar propio perfil."""
    class Meta:
        model  = Usuario
        fields = ['ci', 'nombre', 'apellido', 'telefono', 'correo', 'fechanac', 'sexo']


class ActualizarPerfilSerializer(serializers.ModelSerializer):
    """usurio edita sus propios datos."""
    contrasena_actual = serializers.CharField(write_only=True, required=False)
    contrasena_nueva  = serializers.CharField(write_only=True, required=False)

    class Meta:
        model  = Usuario
        fields = ['nombre', 'apellido', 'telefono', 'correo', 'fechanac', 'sexo',
                  'contrasena_actual', 'contrasena_nueva']

    def validate(self, data):
        """enviar actual contra pa editar"""
        contrasena_nueva   = data.get('contrasena_nueva')
        contrasena_actual  = data.get('contrasena_actual')

        if contrasena_nueva and not contrasena_actual:
            raise serializers.ValidationError(
                {'contrasena_actual': 'Debes enviar tu contraseña actual para cambiarla.'}
            )
        return data

    def update(self, instance, validated_data):
        contrasena_actual = validated_data.pop('contrasena_actual', None)
        contrasena_nueva  = validated_data.pop('contrasena_nueva', None)

        # Actualiza campos 
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # cambiar contraseña solo si verificó la actual
        if contrasena_nueva:
            if not instance.check_password(contrasena_actual):
                raise serializers.ValidationError(
                    {'contrasena_actual': 'Contraseña actual incorrecta.'}
                )
            instance.set_password(contrasena_nueva)

        instance.save()
        return instance