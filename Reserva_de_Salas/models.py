from datetime import timedelta
from django.db import models
from django.utils import timezone

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.PositiveIntegerField()
    habilitada = models.BooleanField(default=True)
    disponibilidad = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
    
    class Meta:
        db_table = 'reserva_de_salas_sala'

    def tiene_reserva_activa(self):
        ahora = timezone.now()
        return self.reservas.filter(
            fecha_hora_inicio__lte=ahora,
            fecha_hora_termino__gt=ahora
        ).exists()


class Reserva(models.Model):
    sala = models.ForeignKey(Sala, related_name='reservas', on_delete=models.CASCADE)
    rut = models.CharField(max_length=12)
    fecha_hora_inicio = models.DateTimeField(auto_now_add=True)
    fecha_hora_termino = models.DateTimeField(blank=True, null=True)
    duracion_minutos = models.PositiveIntegerField(default=120)

    def save(self, *args, **kwargs):
        if self.fecha_hora_inicio is None:
            self.fecha_hora_inicio = timezone.now()
        if not self.duracion_minutos or self.duracion_minutos > 120:
            self.duracion_minutos = 120
        self.fecha_hora_termino = self.fecha_hora_inicio + timedelta(
            minutes=self.duracion_minutos
        )
        super().save(*args, **kwargs)
    
    class Meta:
        db_table = 'reserva_de_salas_reserva'

    def __str__(self):
        return f"Reserva {self.sala.nombre} - {self.rut}"
