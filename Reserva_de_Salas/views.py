from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm

def home(request):
    actualizar_disponibilidad_salas()
    salas = Sala.objects.all()
    ahora = timezone.now()

    reservas_activas = Reserva.objects.filter(
        fecha_hora_inicio__lte=ahora,
        fecha_hora_termino__gt=ahora
    )
    reservas_por_sala = {r.sala_id: r for r in reservas_activas}

    context = {
        'salas': salas,
        'reservas_por_sala': reservas_por_sala,
    }
    return render(request, 'home.html', context)


def sala_detalle(request, pk):
    sala = get_object_or_404(Sala, pk=pk)
    ahora = timezone.now()

    reserva_activa = sala.reservas.filter(
        fecha_hora_inicio__lte=ahora,
        fecha_hora_termino__gt=ahora
    ).first()

    puede_reservar = sala.habilitada and reserva_activa is None

    if request.method == 'POST' and puede_reservar:
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala = sala
            reserva.save()  
            return redirect('home')
    else:
        form = ReservaForm()

    context = {
        'sala': sala,
        'reserva_activa': reserva_activa,
        'puede_reservar': puede_reservar,
        'form': form,
    }
    return render(request, 'sala_detalle.html', context)

def actualizar_disponibilidad_salas():
    ahora = timezone.now()

    salas_con_reserva_activa = Reserva.objects.filter(
        fecha_hora_inicio__lte=ahora,
        fecha_hora_termino__gt=ahora
    ).values_list('sala_id', flat=True)

    Sala.objects.filter(id__in=salas_con_reserva_activa).update(disponibilidad=False)
    Sala.objects.exclude(id__in=salas_con_reserva_activa).update(disponibilidad=True)