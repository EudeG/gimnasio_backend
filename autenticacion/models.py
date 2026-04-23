from django.db import models


class BitacoraAcceso(models.Model):
    fecha       = models.DateTimeField(auto_now_add=True)
    tipo_evento = models.CharField(max_length=20)
    idusuario   = models.IntegerField(blank=True, null=True)
    ip          = models.CharField(max_length=45, blank=True, null=True)
    descripcion = models.CharField(max_length=300, blank=True, null=True)
    exitoso     = models.BooleanField()

    class Meta:
        managed  = False
        db_table = 'bitacora_acceso'

    def __str__(self):
        return f'{self.tipo_evento} — {self.idusuario} — {self.fecha}'


class BitacoraErrores(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    tipo_error = models.CharField(max_length=50, blank=True, null=True)
    modulo     = models.CharField(max_length=100, blank=True, null=True)
    idusuario  = models.IntegerField(blank=True, null=True)
    ip         = models.CharField(max_length=45, blank=True, null=True)
    mensaje    = models.CharField(max_length=500, blank=True, null=True)
    detalle    = models.TextField(blank=True, null=True)

    class Meta:
        managed  = False
        db_table = 'bitacora_errores'

    def __str__(self):
        return f'{self.tipo_error} — {self.modulo}'


class BitacoraOperaciones(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    operacion        = models.CharField(max_length=10)
    tabla            = models.CharField(max_length=50)
    registro_id      = models.TextField(blank=True, null=True)
    datos_anteriores = models.JSONField(blank=True, null=True)
    datos_nuevos     = models.JSONField(blank=True, null=True)
    idusuario        = models.IntegerField(blank=True, null=True)
    ip               = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed  = False
        db_table = 'bitacora_operaciones'

    def __str__(self):
        return f'{self.operacion} en {self.tabla}'