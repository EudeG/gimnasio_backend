from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models


class UsuarioManager(BaseUserManager):
    """indicara django cómo crear usuarios desde código."""

    def create_user(self, ci, nombre, contrasena=None, **extra_fields):
        if not ci:
            raise ValueError('El CI es obligatorio')
        user = self.model(ci=ci, nombre=nombre, **extra_fields)
        user.set_password(contrasena)   # hasheo
        user.save(using=self._db)
        return user

    def create_superuser(self, ci, nombre, contrasena=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(ci, nombre, contrasena, **extra_fields)


class Usuario(AbstractBaseUser):
    ci         = models.IntegerField(primary_key=True)
    nombre     = models.CharField(max_length=40)
    apellido   = models.CharField(max_length=40, blank=True, null=True)
    telefono   = models.CharField(max_length=8,  blank=True, null=True)
    correo     = models.CharField(max_length=40, unique=True, blank=True, null=True)
    fechanac   = models.DateField(blank=True, null=True)
    sexo       = models.CharField(max_length=1,  blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    password   = models.CharField(max_length=128, db_column='contrasena')

    objects = UsuarioManager()

    USERNAME_FIELD  = 'ci'       
    REQUIRED_FIELDS = ['nombre'] 

    class Meta:
        db_table = 'usuario'  
        managed  = False      # la tabla ya existe, django no la toca

    # Propiedades requeridas por django admin
    @property
    def is_staff(self):
        return False

    @property
    def is_active(self):
        return True

    @property
    def is_superuser(self):
        return False

    def has_perm(self, perm, obj=None):
        return False

    def has_module_perms(self, app_label):
        return False

    def __str__(self):
        return f'{self.nombre} {self.apellido or ""} (CI: {self.ci})'
    
class Cliente(models.Model):
    id = models.OneToOneField(
        Usuario, models.DO_NOTHING, db_column='id', primary_key=True
    )
    suscripcionactual = models.CharField(max_length=10, blank=True, null=True)
    fecha_ini_mem     = models.DateField(blank=True, null=True)
    fecha_fin_mem     = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        managed  = False
        db_table = 'cliente'

    def __str__(self):
        return f'Cliente CI: {self.id_id}'


class Instructor(models.Model):
    id = models.OneToOneField(
        Usuario, models.DO_NOTHING, db_column='id', primary_key=True
    )
    especialidad = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed  = False
        db_table = 'instructor'

    def __str__(self):
        return f'Instructor CI: {self.id_id}'


class Nutricionista(models.Model):
    id = models.OneToOneField(
        Usuario, models.DO_NOTHING, db_column='id', primary_key=True
    )
    horaatencion = models.TimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed  = False
        db_table = 'nutricionista'

    def __str__(self):
        return f'Nutricionista CI: {self.id_id}'


class Administrativo(models.Model):
    id = models.OneToOneField(
        Usuario, models.DO_NOTHING, db_column='id', primary_key=True
    )
    cargo      = models.CharField(max_length=20, blank=True, null=True)
    turno      = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed  = False
        db_table = 'administrativo'

    def __str__(self):
        return f'Administrativo CI: {self.id_id}'