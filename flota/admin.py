from django.contrib import admin
from django.utils.html import format_html
from .models import (
    CentroOperacional, Vehiculo, TipoMantenimiento, 
    Proveedor, Mantenimiento, AlertaMantenimiento, 
    ConfiguracionSistema
)

@admin.register(CentroOperacional)
class CentroOperacionalAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'ciudad', 'responsable', 'vehiculos_count', 'activo']
    list_filter = ['activo', 'ciudad']
    search_fields = ['nombre', 'ciudad', 'responsable']
    
    def vehiculos_count(self, obj):
        return obj.vehiculos.count()
    vehiculos_count.short_description = 'Vehículos'

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ['patente', 'marca', 'modelo', 'estado', 'centro_operacion', 'kilometraje_actual']
    list_filter = ['estado', 'marca', 'centro_operacion', 'tipo_vehiculo']
    search_fields = ['patente', 'marca', 'modelo']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('patente', 'marca', 'modelo', 'año', 'tipo_vehiculo')
        }),
        ('Estado y Ubicación', {
            'fields': ('estado', 'centro_operacion', 'kilometraje_actual')
        }),
        ('Detalles Técnicos', {
            'fields': ('numero_chasis', 'numero_motor', 'combustible', 'capacidad_carga')
        }),
        ('Información Financiera', {
            'fields': ('fecha_compra', 'valor_compra')
        }),
        ('Metadatos', {
            'fields': ('observaciones', 'activo', 'fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        })
    )

@admin.register(TipoMantenimiento)
class TipoMantenimientoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'frecuencia_km', 'costo_estimado', 'tiempo_estimado_horas', 'es_preventivo', 'activo']
    list_filter = ['es_preventivo', 'activo']
    search_fields = ['nombre', 'descripcion']

@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'rut', 'telefono', 'email', 'especialidad', 'activo']
    list_filter = ['activo', 'especialidad']
    search_fields = ['nombre', 'rut', 'email']

@admin.register(Mantenimiento)
class MantenimientoAdmin(admin.ModelAdmin):
    list_display = ['vehiculo', 'tipo_mantenimiento', 'estado', 'fecha_programada', 'costo_estimado', 'usuario_programacion']
    list_filter = ['estado', 'tipo', 'fecha_programada', 'tipo_mantenimiento']
    search_fields = ['vehiculo__patente', 'descripcion']
    date_hierarchy = 'fecha_programada'
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información Principal', {
            'fields': ('vehiculo', 'tipo_mantenimiento', 'tipo', 'estado')
        }),
        ('Programación', {
            'fields': ('fecha_programada', 'kilometraje_programado', 'proveedor', 'usuario_programacion')
        }),
        ('Costos y Tiempos', {
            'fields': ('costo_estimado', 'costo_real')
        }),
        ('Detalles', {
            'fields': ('descripcion', 'observaciones')
        }),
        ('Realización', {
            'fields': ('fecha_realizacion', 'kilometraje_realizacion', 'usuario_realizacion')
        })
    )

@admin.register(AlertaMantenimiento)
class AlertaMantenimientoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'vehiculo', 'tipo_alerta', 'nivel', 'resuelta', 'created_at']
    list_filter = ['resuelta', 'nivel', 'tipo_alerta', 'created_at']
    search_fields = ['titulo', 'mensaje', 'vehiculo__patente']
    readonly_fields = ['created_at', 'updated_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('vehiculo')

@admin.register(ConfiguracionSistema)
class ConfiguracionSistemaAdmin(admin.ModelAdmin):
    list_display = ['clave', 'valor', 'tipo_dato', 'fecha_modificacion']
    list_filter = ['tipo_dato']
    search_fields = ['clave', 'descripcion']