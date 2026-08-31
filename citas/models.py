from django.db import models

class Clientes(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre

class Servicios(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.IntegerField()
    duracion_min = models.IntegerField(default=30)


    def __str__(self):
        return self.nombre

class Citas(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('atendida', 'Atendida'),
    ]
    
    # CASCADE: Si se borra un cliente, se borran todas sus citas (relación fuerte)
    cliente = models.ForeignKey(Clientes, on_delete=models.CASCADE, related_name='citas')
    
    # CASCADE: Si se borra un servicio, se borran las citas asociadas (el servicio no puede existir sin sus citas)
    servicio = models.ForeignKey(Servicios, on_delete=models.CASCADE)
    
    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')

    def __str__(self):
        return f"Cita - {self.cliente.nombre} - {self.fecha} {self.hora}"

    class Meta:
        ordering = ['fecha', 'hora']

class Pago(models.Model):
    METODO_PAGO_CHOICES = [
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
        ('otro', 'Otro'),
    ]

    # CASCADE: si se elimina la cita, también se eliminan sus pagos, porque no tienen sentido sin la cita asociada.
    cita = models.ForeignKey(Citas, on_delete=models.CASCADE, related_name='pagos')
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=20, choices=METODO_PAGO_CHOICES, default='efectivo')
    fecha_pago = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago - {self.cita.cliente.nombre} - {self.monto} ({self.metodo_pago})"


