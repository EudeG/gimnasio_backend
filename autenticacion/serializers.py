from rest_framework import serializers


class LoginSerializer(serializers.Serializer):
    ci          = serializers.IntegerField()
    contrasena  = serializers.CharField(write_only=True)
