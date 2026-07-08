from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=200)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    creado_por = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre


class Auditoria(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    accion = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    objeto_id = models.IntegerField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario} - {self.accion} - {self.modelo}"
    
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

@receiver(post_save, sender=Cliente)
def registrar_creacion_edicion(sender, instance, created, **kwargs):
    if instance.creado_por:
        accion = "CREADO" if created else "EDITADO"
        Auditoria.objects.create(
            usuario=instance.creado_por,
            accion=accion,
            modelo="Cliente",
            objeto_id=instance.id
        )

@receiver(post_delete, sender=Cliente)
def registrar_eliminacion(sender, instance, **kwargs):
    if instance.creado_por:
        Auditoria.objects.create(
            usuario=instance.creado_por,
            accion="ELIMINADO",
            modelo="Cliente",
            objeto_id=instance.id
        )

