from django.contrib import admin
from reservas.models import Sede, Espacio, Miembro, Reserva

admin.site.register(Sede)
admin.site.register(Espacio)
admin.site.register(Miembro)
admin.site.register(Reserva)