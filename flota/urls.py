from django.urls import path, include
from . import views

app_name = 'flota'

urlpatterns = [
    # Dashboard principal (adaptativo según usuario)
    path('', views.dashboard_view, name='dashboard'),
    
    # Gestión de Vehículos
    path('vehiculos/', views.VehiculoListView.as_view(), name='vehiculos_list'),
    path('vehiculos/nuevo/', views.VehiculoCreateView.as_view(), name='vehiculo_create'),
    path('vehiculos/<int:pk>/', views.VehiculoDetailView.as_view(), name='vehiculo_detail'),
    path('vehiculos/<int:pk>/editar/', views.VehiculoUpdateView.as_view(), name='vehiculo_edit'),
    
    # Gestión de Mantenimientos
    path('mantenimientos/', views.MantenimientoListView.as_view(), name='mantenimientos_list'),
    path('mantenimientos/nuevo/', views.MantenimientoCreateView.as_view(), name='mantenimiento_create'),
    path('mantenimientos/<int:pk>/', views.MantenimientoDetailView.as_view(), name='mantenimiento_detail'),
    path('mantenimientos/<int:pk>/editar/', views.MantenimientoUpdateView.as_view(), name='mantenimiento_edit'),
    
    # Centro de Alertas
    path('alertas/', views.alertas_view, name='alertas'),
    path('alertas/<int:alerta_id>/resolver/', views.resolver_alerta, name='resolver_alerta'),
    
    # Centro de Reportes
    path('reportes/', views.reportes_view, name='reportes'),
    path('reportes/generar/<str:tipo_reporte>/', views.generar_reporte, name='generar_reporte'),
    
    # API Endpoints para AJAX
    path('api/dashboard/stats/', views.api_dashboard_stats, name='api_dashboard_stats'),
]