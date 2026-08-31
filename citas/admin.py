from django.contrib import admin
from .models import Clientes, Servicios, Citas, Pago

@admin.register(Servicios)
class ServiciosAdmin(admin.ModelAdmin):
    list_display = ("nombre", "precio", "duracion_min")
    search_fields = ("nombre",)
    ordering = ("-precio",)

@admin.register(Clientes)
class ClientesAdmin(admin.ModelAdmin):
    list_display = ("nombre", "telefono")
    search_fields = ("nombre",)
    ordering = ("nombre",)

@admin.register(Citas)
class CitasAdmin(admin.ModelAdmin):
    list_display = ("cliente", "servicio", "estado")
    list_filter = ("estado", "fecha")
    search_fields = ("cliente__nombre", "servicio__nombre")
    ordering = ("estado",)

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ("cita", "monto", "fecha_pago", "metodo_pago")
    list_filter = ("fecha_pago",)
    search_fields = ("cita__cliente__nombre", "cita__servicio__nombre")
    ordering = ("fecha_pago",)