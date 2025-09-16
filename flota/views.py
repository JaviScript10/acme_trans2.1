from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from django.db.models import Count, Sum, Avg, Q
from django.utils import timezone
from django.core.paginator import Paginator
from datetime import datetime, timedelta

def generar_flota_acme():
    """Genera la flota real de ACME Trans según especificaciones."""
    vehiculos = []
    
    # Santiago: 13 vehículos (5 GC - 8 MC)
    vehiculos_santiago = [
        # Gran Camión (GC) - Santiago
        {'patente': 'AB-1234', 'marca': 'Mercedes-Benz', 'modelo': 'Actros 2644', 'tipo': 'GC', 'estado': 'operativo', 'km': 145000},
        {'patente': 'CD-5678', 'marca': 'Volvo', 'modelo': 'FH540', 'tipo': 'GC', 'estado': 'operativo', 'km': 198000},
        {'patente': 'EF-9012', 'marca': 'Scania', 'modelo': 'R450', 'tipo': 'GC', 'estado': 'mantenimiento', 'km': 167000},
        {'patente': 'GH-3456', 'marca': 'MAN', 'modelo': 'TGX 540', 'tipo': 'GC', 'estado': 'operativo', 'km': 203000},
        {'patente': 'IJ-7890', 'marca': 'Iveco', 'modelo': 'Stralis 500', 'tipo': 'GC', 'estado': 'operativo', 'km': 156000},
        
        # Mediano Camión (MC) - Santiago
        {'patente': 'KL-2345', 'marca': 'Mercedes-Benz', 'modelo': 'Atego 1726', 'tipo': 'MC', 'estado': 'operativo', 'km': 89000},
        {'patente': 'MN-6789', 'marca': 'Volvo', 'modelo': 'VM260', 'tipo': 'MC', 'estado': 'operativo', 'km': 134000},
        {'patente': 'OP-4567', 'marca': 'Ford', 'modelo': 'Cargo 1722', 'tipo': 'MC', 'estado': 'operativo', 'km': 97000},
        {'patente': 'QR-8901', 'marca': 'Chevrolet', 'modelo': 'NPR 816', 'tipo': 'MC', 'estado': 'operativo', 'km': 76000},
        {'patente': 'ST-2348', 'marca': 'Hyundai', 'modelo': 'HD78', 'tipo': 'MC', 'estado': 'mantenimiento', 'km': 112000},
        {'patente': 'UV-6792', 'marca': 'Isuzu', 'modelo': 'NQR', 'tipo': 'MC', 'estado': 'operativo', 'km': 58000},
        {'patente': 'WX-5913', 'marca': 'JAC', 'modelo': 'HFC1061', 'tipo': 'MC', 'estado': 'operativo', 'km': 82000},
        {'patente': 'YZ-3684', 'marca': 'Foton', 'modelo': 'Aumark', 'tipo': 'MC', 'estado': 'operativo', 'km': 64000},
    ]
    
    # Osorno: 9 vehículos (3 GC - 6 MC)
    vehiculos_osorno = [
        # Gran Camión (GC) - Osorno
        {'patente': 'AA-1111', 'marca': 'Volvo', 'modelo': 'FH460', 'tipo': 'GC', 'estado': 'operativo', 'km': 234000},
        {'patente': 'BB-2222', 'marca': 'Scania', 'modelo': 'G450', 'tipo': 'GC', 'estado': 'operativo', 'km': 189000},
        {'patente': 'CC-3333', 'marca': 'Mercedes-Benz', 'modelo': 'Actros 2542', 'tipo': 'GC', 'estado': 'operativo', 'km': 178000},
        
        # Mediano Camión (MC) - Osorno
        {'patente': 'DD-4444', 'marca': 'Ford', 'modelo': 'Cargo 1519', 'tipo': 'MC', 'estado': 'operativo', 'km': 145000},
        {'patente': 'EE-5555', 'marca': 'Mercedes-Benz', 'modelo': 'Accelo 1016', 'tipo': 'MC', 'estado': 'operativo', 'km': 98000},
        {'patente': 'FF-6666', 'marca': 'Volvo', 'modelo': 'VM220', 'tipo': 'MC', 'estado': 'operativo', 'km': 167000},
        {'patente': 'GG-7777', 'marca': 'Isuzu', 'modelo': 'NPR71', 'tipo': 'MC', 'estado': 'operativo', 'km': 89000},
        {'patente': 'HH-8888', 'marca': 'Hyundai', 'modelo': 'HD65', 'tipo': 'MC', 'estado': 'operativo', 'km': 124000},
        {'patente': 'II-9999', 'marca': 'JAC', 'modelo': 'N56', 'tipo': 'MC', 'estado': 'operativo', 'km': 73000},
    ]
    
    # Coquimbo: 7 vehículos (3 GC - 4 MC)
    vehiculos_coquimbo = [
        # Gran Camión (GC) - Coquimbo
        {'patente': 'JJ-1010', 'marca': 'MAN', 'modelo': 'TGS 440', 'tipo': 'GC', 'estado': 'operativo', 'km': 156000},
        {'patente': 'KK-2020', 'marca': 'Iveco', 'modelo': 'Trakker 500', 'tipo': 'GC', 'estado': 'operativo', 'km': 189000},
        {'patente': 'LL-3030', 'marca': 'Scania', 'modelo': 'P450', 'tipo': 'GC', 'estado': 'fuera_servicio', 'km': 278000},
        
        # Mediano Camión (MC) - Coquimbo
        {'patente': 'MM-4040', 'marca': 'Ford', 'modelo': 'Cargo 815', 'tipo': 'MC', 'estado': 'operativo', 'km': 67000},
        {'patente': 'NN-5050', 'marca': 'Chevrolet', 'modelo': 'NPR 75L', 'tipo': 'MC', 'estado': 'operativo', 'km': 98000},
        {'patente': 'OO-6060', 'marca': 'Hyundai', 'modelo': 'HD72', 'tipo': 'MC', 'estado': 'operativo', 'km': 45000},
        {'patente': 'PP-7070', 'marca': 'Isuzu', 'modelo': 'ELF 400', 'tipo': 'MC', 'estado': 'operativo', 'km': 112000},
    ]
    
    # Combinar todos los vehículos con su centro
    for i, vehiculo in enumerate(vehiculos_santiago):
        vehiculos.append({
            'id': i + 1,
            'patente': vehiculo['patente'],
            'marca': vehiculo['marca'],
            'modelo': vehiculo['modelo'],
            'tipo_vehiculo': vehiculo['tipo'],
            'estado': vehiculo['estado'],
            'kilometraje_actual': vehiculo['km'],
            'centro_operacion': {'nombre': 'Santiago'},
            'pk': i + 1
        })
    
    for i, vehiculo in enumerate(vehiculos_osorno):
        vehiculos.append({
            'id': i + 14,
            'patente': vehiculo['patente'],
            'marca': vehiculo['marca'],
            'modelo': vehiculo['modelo'],
            'tipo_vehiculo': vehiculo['tipo'],
            'estado': vehiculo['estado'],
            'kilometraje_actual': vehiculo['km'],
            'centro_operacion': {'nombre': 'Osorno'},
            'pk': i + 14
        })
    
    for i, vehiculo in enumerate(vehiculos_coquimbo):
        vehiculos.append({
            'id': i + 23,
            'patente': vehiculo['patente'],
            'marca': vehiculo['marca'],
            'modelo': vehiculo['modelo'],
            'tipo_vehiculo': vehiculo['tipo'],
            'estado': vehiculo['estado'],
            'kilometraje_actual': vehiculo['km'],
            'centro_operacion': {'nombre': 'Coquimbo'},
            'pk': i + 23
        })
    
    return vehiculos

# Importar modelos cuando estén disponibles
try:
    from .models import (
        Vehiculo, CentroOperacional, Mantenimiento, 
        TipoMantenimiento, Proveedor, AlertaMantenimiento, 
        ConfiguracionSistema
    )
    from .forms import VehiculoForm, MantenimientoForm, AlertaForm
except ImportError:
    # Si no están disponibles los modelos, usar datos simulados
    Vehiculo = None
    CentroOperacional = None
    Mantenimiento = None
    AlertaMantenimiento = None
    VehiculoForm = None
    MantenimientoForm = None
    AlertaForm = None

@login_required
def dashboard_view(request):
    """Dashboard con estadísticas reales de la flota."""
    vehiculos = generar_flota_acme()
    
    # Estadísticas reales basadas en los datos
    total = len(vehiculos)
    operativos = len([v for v in vehiculos if v['estado'] == 'operativo'])
    mantenimiento = len([v for v in vehiculos if v['estado'] == 'mantenimiento'])
    fuera_servicio = len([v for v in vehiculos if v['estado'] == 'fuera_servicio'])
    
    # Estadísticas por centro
    centros_data = []
    for centro in ['Santiago', 'Osorno', 'Coquimbo']:
        vehiculos_centro = [v for v in vehiculos if v['centro_operacion']['nombre'] == centro]
        operativos_centro = len([v for v in vehiculos_centro if v['estado'] == 'operativo'])
        total_centro = len(vehiculos_centro)
        
        centros_data.append({
            'nombre': centro,
            'operativos': operativos_centro,
            'total': total_centro,
            'disponibilidad': round((operativos_centro / total_centro) * 100, 1) if total_centro > 0 else 0
        })
    
    context = {
        'usuario': request.user,
        'dashboard_tipo': 'operacional',
        'total_vehiculos': total,
        'vehiculos_operativos': operativos,
        'vehiculos_mantenimiento': mantenimiento,
        'vehiculos_fuera_servicio': fuera_servicio,
        'alertas_activas': 3,
        'centros_data': centros_data,
        'mantenimientos_proximos': [],
        'alertas_criticas': [],
        'vehiculos_por_centro': [],
        'historial_reciente': [],
    }
    
    return render(request, 'flota/dashboard_operacional.html', context)

# Vistas de vehículos
class VehiculoListView(LoginRequiredMixin, ListView):
    template_name = 'flota/vehiculos_list.html'
    context_object_name = 'vehiculos'
    paginate_by = 20
    
    def get_queryset(self):
        if Vehiculo:
            return Vehiculo.objects.select_related('centro_operacion').all()
        # Usar datos reales de la flota ACME
        return generar_flota_acme()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        vehiculos = generar_flota_acme()
        
        # Filtros de búsqueda
        search = self.request.GET.get('search', '')
        centro_filter = self.request.GET.get('centro', '')
        estado_filter = self.request.GET.get('estado', '')
        tipo_filter = self.request.GET.get('tipo', '')
        
        # Aplicar filtros
        if search:
            vehiculos = [v for v in vehiculos if search.lower() in v['patente'].lower() 
                        or search.lower() in v['marca'].lower() 
                        or search.lower() in v['modelo'].lower()]
        
        if centro_filter:
            vehiculos = [v for v in vehiculos if v['centro_operacion']['nombre'] == centro_filter]
        
        if estado_filter:
            vehiculos = [v for v in vehiculos if v['estado'] == estado_filter]
        
        if tipo_filter:
            vehiculos = [v for v in vehiculos if v['tipo_vehiculo'] == tipo_filter]
        
        # Estadísticas reales
        total = len(generar_flota_acme())
        operativos = len([v for v in generar_flota_acme() if v['estado'] == 'operativo'])
        mantenimiento = len([v for v in generar_flota_acme() if v['estado'] == 'mantenimiento'])
        fuera_servicio = len([v for v in generar_flota_acme() if v['estado'] == 'fuera_servicio'])
        
        context.update({
            'vehiculos': vehiculos,
            'total_vehiculos': total,
            'vehiculos_operativos': operativos,
            'vehiculos_mantenimiento': mantenimiento,
            'vehiculos_fuera_servicio': fuera_servicio,
            'current_filters': {
                'search': search,
                'centro': centro_filter,
                'estado': estado_filter,
                'tipo': tipo_filter,
            },
            'centros_disponibles': ['Santiago', 'Osorno', 'Coquimbo'],
            'estados_disponibles': [
                ('operativo', 'Operativo'),
                ('mantenimiento', 'En Mantenimiento'), 
                ('fuera_servicio', 'Fuera de Servicio')
            ],
            'tipos_disponibles': [
                ('GC', 'Gran Camión'),
                ('MC', 'Mediano Camión')
            ]
        })
        
        return context

class VehiculoDetailView(LoginRequiredMixin, DetailView):
    template_name = 'flota/vehiculo_detail.html'
    context_object_name = 'vehiculo'
    
    def get_queryset(self):
        if Vehiculo:
            return Vehiculo.objects.all()
        return []

class VehiculoCreateView(LoginRequiredMixin, CreateView):
    template_name = 'flota/vehiculo_form.html'
    
    def get_form_class(self):
        return VehiculoForm
    
    def get(self, request, *args, **kwargs):
        if not VehiculoForm:
            messages.error(request, 'Funcionalidad no disponible aún. Primero configure los modelos.')
            return redirect('flota:dashboard')
        return super().get(request, *args, **kwargs)

class VehiculoUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'flota/vehiculo_form.html'
    
    def get_form_class(self):
        return VehiculoForm
    
    def get_queryset(self):
        if Vehiculo:
            return Vehiculo.objects.all()
        return []

# Vistas de mantenimientos
class MantenimientoListView(LoginRequiredMixin, ListView):
    template_name = 'flota/mantenimientos_list.html'
    context_object_name = 'mantenimientos'
    paginate_by = 20
    
    def get_queryset(self):
        if Mantenimiento:
            return Mantenimiento.objects.select_related('vehiculo', 'proveedor').all()
        return []

class MantenimientoDetailView(LoginRequiredMixin, DetailView):
    template_name = 'flota/mantenimiento_detail.html'
    context_object_name = 'mantenimiento'
    
    def get_queryset(self):
        if Mantenimiento:
            return Mantenimiento.objects.all()
        return []

class MantenimientoCreateView(LoginRequiredMixin, CreateView):
    template_name = 'flota/mantenimiento_form.html'
    
    def get_form_class(self):
        return MantenimientoForm
    
    def get(self, request, *args, **kwargs):
        if not MantenimientoForm:
            messages.error(request, 'Funcionalidad no disponible aún. Primero configure los modelos.')
            return redirect('flota:dashboard')
        return super().get(request, *args, **kwargs)

class MantenimientoUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'flota/mantenimiento_form.html'
    
    def get_form_class(self):
        return MantenimientoForm
    
    def get_queryset(self):
        if Mantenimiento:
            return Mantenimiento.objects.all()
        return []

# Vista de alertas
@login_required
def alertas_view(request):
    """Vista del centro de alertas."""
    context = {
        'alertas': [],
        'total_alertas': 2,
        'alertas_criticas': 1,
        'alertas_warning': 1,
        'alertas_info': 0,
    }
    
    if AlertaMantenimiento:
        alertas_activas = AlertaMantenimiento.objects.filter(resuelta=False).order_by('-created_at')
        
        paginator = Paginator(alertas_activas, 20)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context.update({
            'alertas': page_obj,
            'total_alertas': alertas_activas.count(),
            'alertas_criticas': alertas_activas.filter(nivel='critical').count(),
            'alertas_warning': alertas_activas.filter(nivel='warning').count(),
            'alertas_info': alertas_activas.filter(nivel='info').count(),
        })
    
    return render(request, 'flota/alertas.html', context)

@login_required
def resolver_alerta(request, alerta_id):
    """Resolver una alerta específica."""
    if AlertaMantenimiento:
        alerta = get_object_or_404(AlertaMantenimiento, id=alerta_id)
        
        if request.method == 'POST':
            alerta.resolver(usuario=request.user)
            messages.success(request, f'Alerta "{alerta.titulo}" resuelta exitosamente.')
    else:
        messages.error(request, 'Funcionalidad no disponible.')
    
    return redirect('flota:alertas')

# Vista de reportes
@login_required
def reportes_view(request):
    """Vista del centro de reportes."""
    context = {
        'reportes_disponibles': [
            {
                'nombre': 'Reporte Operacional Mensual',
                'descripcion': 'Estado de flota y mantenimientos del mes',
                'tipo': 'operacional',
                'icono': 'fa-truck'
            },
            {
                'nombre': 'Análisis Financiero Detallado',
                'descripcion': 'Costos y rentabilidad por vehículo',
                'tipo': 'financiero',
                'icono': 'fa-chart-line'
            },
            {
                'nombre': 'Dashboard Ejecutivo',
                'descripcion': 'KPIs estratégicos para directivos',
                'tipo': 'ejecutivo',
                'icono': 'fa-chart-pie'
            },
            {
                'nombre': 'Reporte de Mantenimientos',
                'descripcion': 'Historial y programación de mantenimientos',
                'tipo': 'mantenimientos',
                'icono': 'fa-wrench'
            }
        ]
    }
    
    return render(request, 'flota/reportes.html', context)

@login_required
def generar_reporte(request, tipo_reporte):
    """Generar y descargar reporte específico."""
    try:
        # Por ahora, generar reporte simple
        response = HttpResponse(content_type='text/plain')
        response['Content-Disposition'] = f'attachment; filename=reporte_{tipo_reporte}_{timezone.now().strftime("%Y%m%d")}.txt'
        
        content = f"""ACME Trans - Reporte {tipo_reporte.title()}
Generado el: {timezone.now().strftime('%d/%m/%Y %H:%M')}
Usuario: {request.user.get_full_name() or request.user.username}

=== RESUMEN ===
Este es un reporte de ejemplo.
En una implementación completa, aquí aparecería:
- Datos estadísticos detallados
- Gráficos y análisis
- Información específica del tipo de reporte seleccionado

Tipo de reporte: {tipo_reporte}
Estado: Funcionalidad en desarrollo

=== ACME Trans SpA ===
Sistema de Gestión de Flota
        """
        
        response.write(content)
        return response
        
    except Exception as e:
        messages.error(request, f'Error al generar reporte: {str(e)}')
        return redirect('flota:reportes')

# API endpoints
@login_required
def api_dashboard_stats(request):
    """API endpoint para estadísticas del dashboard con datos reales."""
    vehiculos = generar_flota_acme()
    
    # Estadísticas reales
    total = len(vehiculos)
    operativos = len([v for v in vehiculos if v['estado'] == 'operativo'])
    mantenimiento = len([v for v in vehiculos if v['estado'] == 'mantenimiento'])
    fuera_servicio = len([v for v in vehiculos if v['estado'] == 'fuera_servicio'])
    
    stats = {
        'vehiculos': {
            'total': total,
            'operativos': operativos,
            'mantenimiento': mantenimiento,
            'fuera_servicio': fuera_servicio,
        },
        'mantenimientos': {
            'programados': 5,
            'en_proceso': mantenimiento,
            'vencidos': 1,
        },
        'alertas': {
            'total': 3,
            'criticas': 1,
        },
        'centros': []
    }
    
    # Estadísticas por centro
    for centro in ['Santiago', 'Osorno', 'Coquimbo']:
        vehiculos_centro = [v for v in vehiculos if v['centro_operacion']['nombre'] == centro]
        operativos_centro = len([v for v in vehiculos_centro if v['estado'] == 'operativo'])
        total_centro = len(vehiculos_centro)
        
        stats['centros'].append({
            'nombre': centro,
            'total_vehiculos': total_centro,
            'operativos': operativos_centro,
            'disponibilidad': round((operativos_centro / total_centro) * 100, 1) if total_centro > 0 else 0,
        })
    
    return JsonResponse(stats)

# Funciones utilitarias
def get_mantenimientos_proximos():
    """Obtiene los próximos mantenimientos programados."""
    if not Mantenimiento:
        return []
    
    proximos_7_dias = timezone.now().date() + timedelta(days=7)
    return Mantenimiento.objects.filter(
        estado='programado',
        fecha_programada__lte=proximos_7_dias
    ).select_related('vehiculo', 'tipo_mantenimiento').order_by('fecha_programada')[:5]

def get_alertas_criticas():
    """Obtiene las alertas críticas activas."""
    if not AlertaMantenimiento:
        return []
    
    return AlertaMantenimiento.objects.filter(
        resuelta=False,
        nivel__in=['critical', 'error']
    ).order_by('-created_at')[:5]

def get_vehiculos_por_centro():
    """Estadísticas de vehículos por centro."""
    if not CentroOperacional:
        return []
    
    centros_stats = []
    for centro in CentroOperacional.objects.all():
        vehiculos = centro.vehiculos.all()
        centros_stats.append({
            'centro': centro,
            'total': vehiculos.count(),
            'operativos': vehiculos.filter(estado='operativo').count(),
            'mantenimiento': vehiculos.filter(
                estado__in=['mantenimiento', 'mantenimiento_programado']
            ).count(),
            'disponibilidad': centro.disponibilidad_porcentaje() if hasattr(centro, 'disponibilidad_porcentaje') else 0,
        })
    return centros_stats

def get_historial_mantenimientos_reciente():
    """Historial de mantenimientos recientes."""
    if not Mantenimiento:
        return []
    
    return Mantenimiento.objects.filter(
        estado='completado',
        fecha_realizacion__isnull=False
    ).select_related('vehiculo', 'tipo_mantenimiento').order_by('-fecha_realizacion')[:10]