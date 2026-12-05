# Modelos de "Malecón Hub" (Avance 1, Actividad 2).
# Corresponden al diseño de la Actividad 1: cuatro entidades (Sede, Espacio, Miembro, Reserva).
# No hubo cambios respecto al diseño.
#
# Relaciones (uno a muchos, con la clave foránea en el lado "muchos"):
#   - Sede 1 --- N Espacio: cada espacio pertenece a una sede.
#   - Miembro 1 --- N Reserva: un miembro solicita muchas reservas.
#   - Espacio 1 --- N Reserva: un espacio tiene muchas reservas.
#
# El tipo de espacio, la ciudad de la sede y el estado de la reserva son opciones fijas
# (choices), porque el caso las enumera.

from django.db import models
class Sede(models.Model):
    CIUDADES = [
        ('Guayaquil', 'Guayaquil'),
        ('Samborondón', 'Samborondón'),
    ]
    nombre = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=20, choices=CIUDADES)

    def __str__(self):
        return f'{self.nombre} ({self.ciudad})'

class Espacio(models.Model):
    TIPOS = [
        ('escritorio', 'Escritorio individual'),
        ('sala', 'Sala de reuniones'),
        ('oficina', 'Oficina privada'),
    ]
    sede = models.ForeignKey(Sede, on_delete=models.PROTECT, related_name='espacios')
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    capacidad = models.PositiveIntegerField()
    precio_hora = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f'{self.nombre} - {self.sede.nombre}'

class Miembro(models.Model):
    nombre = models.CharField(max_length=60)
    apellido = models.CharField(max_length=60)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f'{self.nombre} {self.apellido}'

class Reserva(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('rechazada', 'Rechazada'),
    ]
    miembro = models.ForeignKey(Miembro, on_delete=models.PROTECT, related_name='reservas')
    espacio = models.ForeignKey(Espacio, on_delete=models.PROTECT, related_name='reservas')
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')

    def __str__(self):
        return f'Reserva {self.id}: {self.miembro} - {self.espacio} ({self.fecha})'