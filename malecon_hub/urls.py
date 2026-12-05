from django.contrib import admin
from django.urls import path
from reservas.views import (inicio,
                            listaSedes, nuevaSede, editarSede, eliminarSede,
                            listaEspacios, nuevoEspacio, editarEspacio, eliminarEspacio,
                            listaMiembros, nuevoMiembro, editarMiembro, eliminarMiembro,
                            listaReservas, nuevaReserva, editarReserva, eliminarReserva,
                            confirmarReserva, rechazarReserva)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),

    path('sedes/', listaSedes, name='sedes'),
    path('sedes/nueva/', nuevaSede, name='sede_nueva'),
    path('sedes/editar/<int:id>/', editarSede, name='sede_editar'),
    path('sedes/eliminar/<int:id>/', eliminarSede, name='sede_eliminar'),

    path('espacios/', listaEspacios, name='espacios'),
    path('espacios/nuevo/', nuevoEspacio, name='espacio_nuevo'),
    path('espacios/editar/<int:id>/', editarEspacio, name='espacio_editar'),
    path('espacios/eliminar/<int:id>/', eliminarEspacio, name='espacio_eliminar'),

    path('miembros/', listaMiembros, name='miembros'),
    path('miembros/nuevo/', nuevoMiembro, name='miembro_nuevo'),
    path('miembros/editar/<int:id>/', editarMiembro, name='miembro_editar'),
    path('miembros/eliminar/<int:id>/', eliminarMiembro, name='miembro_eliminar'),

    path('reservas/', listaReservas, name='reservas'),
    path('reservas/nueva/', nuevaReserva, name='reserva_nueva'),
    path('reservas/editar/<int:id>/', editarReserva, name='reserva_editar'),
    path('reservas/eliminar/<int:id>/', eliminarReserva, name='reserva_eliminar'),
    path('reservas/confirmar/<int:id>/', confirmarReserva, name='reserva_confirmar'),
    path('reservas/rechazar/<int:id>/', rechazarReserva, name='reserva_rechazar'),
]