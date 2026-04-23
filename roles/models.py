from django.db import models


class Rol(models.Model):
    tipo        = models.CharField(max_length=15)
    descripcion = models.CharField(max_length=30, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed  = False
        db_table = 'rol'

    def __str__(self):
        return self.tipo