from django.forms import modelform_factory
from django.shortcuts import render, redirect
from django.db.models import ProtectedError, Q
from reservas.forms import ReservaForm
from reservas.models import Sede, Espacio, Miembro, Reserva

SedeForm = modelform_factory(Sede, exclude=[])
EspacioForm = modelform_factory(Espacio, exclude=[])
MiembroForm = modelform_factory(Miembro, exclude=[])

def inicio(request):
    return render(request, 'reservas/inicio.html')

def listaSedes(request):
    sedes = Sede.objects.all()
    context = {'todas_sedes': sedes}
    return render(request, 'reservas/sedes.html', context)

def nuevaSede(request):
    if request.method == "POST":  # fase 2
        formaSede = SedeForm(request.POST)
        if formaSede.is_valid():
            formaSede.save()
            return redirect('sedes')
        else:
            return render(request, 'reservas/nueva_sede.html', {'formaSede': formaSede})
    else:  # fase 1
        formaSede = SedeForm()  # formulario vacío
        return render(request, 'reservas/nueva_sede.html', {'formaSede': formaSede})

def editarSede(request, id):
    if request.method == "POST":  # fase 2
        sede = Sede.objects.get(pk=id)
        formaSede = SedeForm(request.POST, instance=sede)
        if formaSede.is_valid():
            formaSede.save()
            return redirect('sedes')
        else:
            return render(request, 'reservas/editar_sede.html', {'formaSede': formaSede})
    else:  # fase 1: formulario lleno con lo que hay en la BD
        sede = Sede.objects.get(pk=id)
        formaSede = SedeForm(instance=sede)
        return render(request, 'reservas/editar_sede.html', {'formaSede': formaSede})

def eliminarSede(request, id):
    sede = Sede.objects.get(pk=id)
    if request.method == "POST":
        sede.delete()
        return redirect('sedes')
    return render(request, 'reservas/eliminar_sede.html', {'sede': sede})

def listaEspacios(request):
    espacios = Espacio.objects.all()
    context = {'todos_espacios': espacios}
    return render(request, 'reservas/espacios.html', context)

def nuevoEspacio(request):
    if request.method == "POST":  # fase 2
        formaEspacio = EspacioForm(request.POST)
        if formaEspacio.is_valid():
            formaEspacio.save()
            return redirect('espacios')
        else:
            return render(request, 'reservas/nuevo_espacio.html', {'formaEspacio': formaEspacio})
    else:  # fase 1
        formaEspacio = EspacioForm()
        return render(request, 'reservas/nuevo_espacio.html', {'formaEspacio': formaEspacio})

def editarEspacio(request, id):
    if request.method == "POST":  # fase 2
        espacio = Espacio.objects.get(pk=id)
        formaEspacio = EspacioForm(request.POST, instance=espacio)
        if formaEspacio.is_valid():
            formaEspacio.save()
            return redirect('espacios')
        else:
            return render(request, 'reservas/editar_espacio.html', {'formaEspacio': formaEspacio})
    else:  # fase 1
        espacio = Espacio.objects.get(pk=id)
        formaEspacio = EspacioForm(instance=espacio)
        return render(request, 'reservas/editar_espacio.html', {'formaEspacio': formaEspacio})

def eliminarEspacio(request, id):
    espacio = Espacio.objects.get(pk=id)
    if request.method == "POST":
        try:
            espacio.delete()
            return redirect('espacios')
        except ProtectedError:
            error = 'No se puede eliminar: el espacio tiene reservas registradas.'
            return render(request, 'reservas/eliminar_espacio.html', {'espacio': espacio, 'error': error})
    return render(request, 'reservas/eliminar_espacio.html', {'espacio': espacio})

def listaMiembros(request):
    miembros = Miembro.objects.all()
    context = {'todos_miembros': miembros}
    return render(request, 'reservas/miembros.html', context)

def nuevoMiembro(request):
    if request.method == "POST":  # fase 2
        formaMiembro = MiembroForm(request.POST)
        if formaMiembro.is_valid():
            formaMiembro.save()
            return redirect('miembros')
        else:
            return render(request, 'reservas/nuevo_miembro.html', {'formaMiembro': formaMiembro})
    else:  # fase 1
        formaMiembro = MiembroForm()
        return render(request, 'reservas/nuevo_miembro.html', {'formaMiembro': formaMiembro})

def editarMiembro(request, id):
    if request.method == "POST":  # fase 2
        miembro = Miembro.objects.get(pk=id)
        formaMiembro = MiembroForm(request.POST, instance=miembro)
        if formaMiembro.is_valid():
            formaMiembro.save()
            return redirect('miembros')
        else:
            return render(request, 'reservas/editar_miembro.html', {'formaMiembro': formaMiembro})
    else:  # fase 1
        miembro = Miembro.objects.get(pk=id)
        formaMiembro = MiembroForm(instance=miembro)
        return render(request, 'reservas/editar_miembro.html', {'formaMiembro': formaMiembro})

def eliminarMiembro(request, id):
    miembro = Miembro.objects.get(pk=id)
    if request.method == "POST":
        try:
            miembro.delete()
            return redirect('miembros')
        except ProtectedError:
            error = 'No se puede eliminar: el miembro tiene reservas registradas.'
            return render(request, 'reservas/eliminar_miembro.html', {'miembro': miembro, 'error': error})
    return render(request, 'reservas/eliminar_miembro.html', {'miembro': miembro})

def listaReservas(request):
    reservas = Reserva.objects.all()
    # búsqueda: por nombre del miembro o del espacio, y por estado
    q = request.GET.get('q', '')
    estado = request.GET.get('estado', '')
    if q:
        reservas = reservas.filter(Q(miembro__nombre__icontains=q) |
                                   Q(miembro__apellido__icontains=q) |
                                   Q(espacio__nombre__icontains=q))
    if estado:
        reservas = reservas.filter(estado=estado)
    context = {'todas_reservas': reservas, 'q': q, 'estado': estado, 'estados': Reserva.ESTADOS}
    return render(request, 'reservas/reservas.html', context)

def nuevaReserva(request):
    if request.method == "POST":  # fase 2
        formaReserva = ReservaForm(request.POST)
        if formaReserva.is_valid():
            formaReserva.save()  # el estado queda "pendiente" por defecto
            return redirect('reservas')
        else:
            return render(request, 'reservas/nueva_reserva.html', {'formaReserva': formaReserva})
    else:  # fase 1
        formaReserva = ReservaForm()
        return render(request, 'reservas/nueva_reserva.html', {'formaReserva': formaReserva})

def editarReserva(request, id):
    if request.method == "POST":  # fase 2
        reserva = Reserva.objects.get(pk=id)
        formaReserva = ReservaForm(request.POST, instance=reserva)
        if formaReserva.is_valid():
            formaReserva.save()
            return redirect('reservas')
        else:
            return render(request, 'reservas/editar_reserva.html', {'formaReserva': formaReserva})
    else:  # fase 1
        reserva = Reserva.objects.get(pk=id)
        formaReserva = ReservaForm(instance=reserva)
        return render(request, 'reservas/editar_reserva.html', {'formaReserva': formaReserva})

def eliminarSede(request, id):
    sede = Sede.objects.get(pk=id)
    if request.method == "POST":
        try:
            sede.delete()
            return redirect('sedes')
        except ProtectedError:
            error = 'No se puede eliminar: la sede tiene espacios registrados.'
            return render(request, 'reservas/eliminar_sede.html', {'sede': sede, 'error': error})
    return render(request, 'reservas/eliminar_sede.html', {'sede': sede})

def listaReservas(request):
    reservas = Reserva.objects.all()
    # búsqueda: por nombre del miembro o del espacio, y por estado
    q = request.GET.get('q', '')
    estado = request.GET.get('estado', '')
    if q:
        reservas = reservas.filter(Q(miembro__nombre__icontains=q) |
                                   Q(miembro__apellido__icontains=q) |
                                   Q(espacio__nombre__icontains=q))
    if estado:
        reservas = reservas.filter(estado=estado)
    context = {'todas_reservas': reservas, 'q': q, 'estado': estado, 'estados': Reserva.ESTADOS}
    return render(request, 'reservas/reservas.html', context)

def nuevaReserva(request):
    if request.method == "POST":  # fase 2
        formaReserva = ReservaForm(request.POST)
        if formaReserva.is_valid():
            formaReserva.save()  # el estado queda "pendiente" por defecto
            return redirect('reservas')
        else:
            return render(request, 'reservas/nueva_reserva.html', {'formaReserva': formaReserva})
    else:  # fase 1
        formaReserva = ReservaForm()
        return render(request, 'reservas/nueva_reserva.html', {'formaReserva': formaReserva})

def editarReserva(request, id):
    if request.method == "POST":  # fase 2
        reserva = Reserva.objects.get(pk=id)
        formaReserva = ReservaForm(request.POST, instance=reserva)
        if formaReserva.is_valid():
            formaReserva.save()
            return redirect('reservas')
        else:
            return render(request, 'reservas/editar_reserva.html', {'formaReserva': formaReserva})
    else:  # fase 1
        reserva = Reserva.objects.get(pk=id)
        formaReserva = ReservaForm(instance=reserva)
        return render(request, 'reservas/editar_reserva.html', {'formaReserva': formaReserva})

def eliminarReserva(request, id):
    reserva = Reserva.objects.get(pk=id)
    if request.method == "POST":
        reserva.delete()
        return redirect('reservas')
    return render(request, 'reservas/eliminar_reserva.html', {'reserva': reserva})

def confirmarReserva(request, id):
    reserva = Reserva.objects.get(pk=id)
    if request.method == "POST" and reserva.estado == 'pendiente':
        reserva.estado = 'confirmada'
        reserva.save()
    return redirect('reservas')

def rechazarReserva(request, id):
    reserva = Reserva.objects.get(pk=id)
    if request.method == "POST" and reserva.estado == 'pendiente':
        reserva.estado = 'rechazada'
        reserva.save()
    return redirect('reservas')