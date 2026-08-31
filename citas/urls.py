from django.urls import path
from .views import (
    cita_pagado,
    citas_ingresos,
    citas_lista,
    servicios_iva,
    servicios_lista,
    servicios_resumen,
)

urlpatterns = [
    path('', servicios_lista, name='servicios_lista'),
    path('iva/', servicios_iva, name='servicios_iva'),
    path('resumen/', servicios_resumen, name='servicios_resumen'),
    path('citas/', citas_lista, name='citas_lista'),
    path('citas/ingresos/', citas_ingresos, name='citas_ingresos'),
    path('<int:numero>/pagado/', cita_pagado, name='cita_pagado'),
]
