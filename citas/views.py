from django.shortcuts import render
from django.http import Http404
from .models import Citas, Servicios


def servicios_lista(request):
    servicios = Servicios.objects.all().order_by('nombre')
    return render(request, 'citas/servicios_lista.html', {'servicios': servicios})


def servicios_iva(request):
    servicios = []
    for servicio in Servicios.objects.all().order_by('precio'):
        precio = float(servicio.precio)
        precio_con_iva = round(precio * 1.19)
        servicios.append({
            'nombre': servicio.nombre,
            'precio': servicio.precio,
            'precio_con_iva': precio_con_iva,
        })
    return render(request, 'citas/servicios_iva.html', {'servicios': servicios})


def servicios_resumen(request):
    servicios = list(Servicios.objects.all())

    total_servicios = len(servicios)
    total_precios = 0
    precio_mas_caro = 0

    for servicio in servicios:
        total_precios += servicio.precio
        if servicio.precio > precio_mas_caro:
            precio_mas_caro = servicio.precio

    promedio = total_precios / total_servicios if total_servicios else 0

    return render(request, 'citas/servicios_resumen.html', {
        'total_servicios': total_servicios,
        'precio_promedio': promedio,
        'precio_mas_caro': precio_mas_caro,
    })


def citas_lista(request):
    citas = Citas.objects.select_related('cliente', 'servicio').all().order_by('fecha', 'hora')
    return render(request, 'citas/citas_lista.html', {'citas': citas})


def citas_ingresos(request):
    total_facturado = 0
    citas_atendidas = Citas.objects.filter(estado='atendida').select_related('servicio')

    for cita in citas_atendidas:
        total_facturado += cita.servicio.precio

    return render(request, 'citas/citas_ingresos.html', {
        'total_facturado': total_facturado,
    })


def citas_pendientes(request):
    citas_pendientes = Citas.objects.filter(estado='pendiente').select_related('cliente', 'servicio').order_by('fecha', 'hora')

    if not citas_pendientes:
        return render(request, 'citas/citas_pendientes.html', {
            'mensaje': 'No hay citas pendientes en este momento.',
            'total_pendientes': 0,
            'citas': [],
        })

    return render(request, 'citas/citas_pendientes.html', {
        'mensaje': '',
        'total_pendientes': citas_pendientes.count(),
        'citas': citas_pendientes,
    })


def cita_pagado(request, numero):
    try:
        cita = Citas.objects.get(pk=numero)
    except Citas.DoesNotExist:
        raise Http404('La cita no existe.')

    total_pagado = 0
    for pago in cita.pagos.all():
        total_pagado += pago.monto

    return render(request, 'citas/cita_pagado.html', {
        'cita': cita,
        'total_pagado': total_pagado,
    })
