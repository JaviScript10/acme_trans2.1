from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

class CentroOperacional(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.TextField()
    ciudad = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    responsable = models.CharField(max_length=100)
    capacidad_maxima = models.IntegerField(default=20)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Centro Operacional"
        verbose_name_plural = "Centros Operacionales"
    
    def __str__(self):
        return self.nombre
    
    def vehiculos_count(self):
        return self.vehiculos.count()
    
    def vehiculos_operativos(self):
        return self.vehiculos.filter(estado='operativo').count()
    
    def disponibilidad_porcentaje(self):
        total = self.vehiculos.count()
        operativos = self.vehiculos_operativos()
        return round((operativos / total) * 100, 1) if total > 0 else 0

class Vehiculo(models.Model):
    ESTADO_CHOICES = [
        ('operativo', 'Operativo'),
        ('mantenimiento', 'En Mantenimiento'),
        ('fuera_servicio', 'Fuera de Servicio'),
        ('reserva', 'En Reserva'),
    ]
    
    TIPO_CHOICES = [
        ('camion_carga', 'Camión de Carga'),
        ('camioneta', 'Camioneta'),
        ('automovil', 'Automóvil'),
        ('bus', 'Bus'),
        ('otro', 'Otro'),
    ]
    
    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    año = models.IntegerField()
    tipo_vehiculo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='camion_carga')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='operativo')
    kilometraje_actual = models.IntegerField(default=0)
    fecha_compra = models.DateField()
    valor_compra = models.DecimalField(max_digits=12, decimal_places=0)
    centro_operacion = models.ForeignKey(CentroOperacional, on_delete=models.CASCADE, related_name='vehiculos')
    combustible = models.CharField(max_length=20, default='diesel')
    capacidad_carga = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    numero_chasis = models.CharField(max_length=50, unique=True)
    numero_motor = models.CharField(max_length=50)
    observaciones = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"
        ordering = ['patente']
    
    def __str__(self):
        return f"{self.patente} - {self.marca} {self.modelo}"
    
    def get_absolute_url(self):
        return reverse('flota:vehiculo_detail', kwargs={'pk': self.pk})
    
    def proximo_mantenimiento_km(self):
        # Cada 10,000 km según configuración
        return ((self.kilometraje_actual // 10000) + 1) * 10000
    
    def km_hasta_mantenimiento(self):
        return self.proximo_mantenimiento_km() - self.kilometraje_actual
    
    def necesita_mantenimiento(self):
        return self.km_hasta_mantenimiento() <= 500
    
    def costo_mantenimiento_anual(self):
        # Cálculo basado en mantenimientos del último año
        desde = timezone.now() - timedelta(days=365)
        total = self.mantenimientos.filter(
            fecha_realizacion__gte=desde,
            estado='completado'
        ).aggregate(total=models.Sum('costo_real'))['total']
        return total or 0
    
    def costo_mantenimiento_mensual(self):
        return self.costo_mantenimiento_anual() / 12

class TipoMantenimiento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    frecuencia_km = models.IntegerField(help_text="Cada cuántos km se debe realizar")
    costo_estimado = models.DecimalField(max_digits=10, decimal_places=0)
    tiempo_estimado_horas = models.IntegerField()
    es_preventivo = models.BooleanField(default=True)
    activo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Tipo de Mantenimiento"
        verbose_name_plural = "Tipos de Mantenimiento"
    
    def __str__(self):
        return self.nombre

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12)
    direccion = models.TextField()
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    contacto_principal = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
    
    def __str__(self):
        return self.nombre

class Mantenimiento(models.Model):
    ESTADO_CHOICES = [
        ('programado', 'Programado'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
    ]
    
    TIPO_CHOICES = [
        ('preventivo', 'Preventivo'),
        ('correctivo', 'Correctivo'),
        ('emergencia', 'Emergencia'),
    ]
    
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='mantenimientos')
    tipo_mantenimiento = models.ForeignKey(TipoMantenimiento, on_delete=models.CASCADE)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='preventivo')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='programado')
    fecha_programada = models.DateField()
    fecha_realizacion = models.DateField(null=True, blank=True)
    kilometraje_programado = models.IntegerField()
    kilometraje_realizacion = models.IntegerField(null=True, blank=True)
    costo_estimado = models.DecimalField(max_digits=10, decimal_places=0)
    costo_real = models.DecimalField(max_digits=10, decimal_places=0, null=True, blank=True)
    descripcion = models.TextField()
    observaciones = models.TextField(blank=True)
    usuario_programacion = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mantenimientos_programados')
    usuario_realizacion = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='mantenimientos_realizados')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Mantenimiento"
        verbose_name_plural = "Mantenimientos"
        ordering = ['-fecha_programada']
    
    def __str__(self):
        return f"{self.vehiculo.patente} - {self.tipo_mantenimiento.nombre} ({self.fecha_programada})"
    
    def get_absolute_url(self):
        return reverse('flota:mantenimiento_detail', kwargs={'pk': self.pk})
    
    def esta_vencido(self):
        return self.estado == 'programado' and self.fecha_programada < timezone.now().date()
    
    def dias_hasta_vencimiento(self):
        if self.fecha_programada:
            delta = self.fecha_programada - timezone.now().date()
            return delta.days
        return None
    
    def desviacion_costo(self):
        if self.costo_real and self.costo_estimado:
            return ((self.costo_real - self.costo_estimado) / self.costo_estimado) * 100
        return 0

class AlertaMantenimiento(models.Model):
    NIVEL_CHOICES = [
        ('info', 'Información'),
        ('warning', 'Advertencia'),
        ('error', 'Error'),
        ('critical', 'Crítico'),
    ]
    
    TIPO_CHOICES = [
        ('mantenimiento_vencido', 'Mantenimiento Vencido'),
        ('kilometraje_alto', 'Kilometraje Alto'),
        ('costo_excedido', 'Costo Excedido'),
        ('vehiculo_inactivo', 'Vehículo Inactivo'),
        ('mantenimiento_programado', 'Mantenimiento Programado'),
        ('cambio_estado', 'Cambio de Estado'),
    ]
    
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='alertas')
    mantenimiento = models.ForeignKey(Mantenimiento, on_delete=models.CASCADE, null=True, blank=True)
    tipo_alerta = models.CharField(max_length=30, choices=TIPO_CHOICES)
    nivel = models.CharField(max_length=10, choices=NIVEL_CHOICES, default='info')
    titulo = models.CharField(max_length=200)
    mensaje = models.TextField()
    resuelta = models.BooleanField(default=False)
    fecha_resolucion = models.DateTimeField(null=True, blank=True)
    usuario_asignado = models.ForeignKey(User, on_delete=models.CASCADE, related_name='alertas_asignadas')
    usuario_resolucion = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='alertas_resueltas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Alerta de Mantenimiento"
        verbose_name_plural = "Alertas de Mantenimiento"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.titulo} - {self.vehiculo.patente}"
    
    def resolver(self, usuario):
        self.resuelta = True
        self.fecha_resolucion = timezone.now()
        self.usuario_resolucion = usuario
        self.save()
    
    def marcar_como_leida(self, usuario):
        # Lógica adicional si necesitas tracking de lectura
        pass

class ConfiguracionSistema(models.Model):
    clave = models.CharField(max_length=100, unique=True)
    valor = models.TextField()
    descripcion = models.TextField(blank=True)
    tipo_dato = models.CharField(max_length=20, choices=[
        ('string', 'Texto'),
        ('integer', 'Número Entero'),
        ('decimal', 'Número Decimal'),
        ('boolean', 'Verdadero/Falso'),
    ], default='string')
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Configuración del Sistema"
        verbose_name_plural = "Configuraciones del Sistema"
    
    def __str__(self):
        return f"{self.clave}: {self.valor}"
    
    @classmethod
    def get_config(cls):
        configs = {}
        for config in cls.objects.all():
            if config.tipo_dato == 'integer':
                configs[config.clave] = int(config.valor)
            elif config.tipo_dato == 'decimal':
                configs[config.clave] = float(config.valor)
            elif config.tipo_dato == 'boolean':
                configs[config.clave] = config.valor.lower() in ['true', '1', 'yes']
            else:
                configs[config.clave] = config.valor
        return configs