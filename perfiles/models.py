from django.db import models
from usuarios.models import Usuario, Administrativo
from roles.models import Rol


class Perfil(models.Model):
    fechaasignacion = models.DateField()
    estado          = models.CharField(max_length=10)
    idadm           = models.ForeignKey(
        Administrativo, models.DO_NOTHING, db_column='idadm', blank=True, null=True
    )
    idrol           = models.ForeignKey(
        Rol, models.DO_NOTHING, db_column='idrol'
    )
    idusuario       = models.ForeignKey(
        Usuario, models.DO_NOTHING, db_column='idusuario'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed  = False
        db_table = 'perfil'

    def __str__(self):
        return f'Perfil {self.idusuario_id} — {self.idrol}'