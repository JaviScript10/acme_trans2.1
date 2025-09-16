from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from flota.models import (
    CentroOperacional, TipoMantenimiento, Proveedor, 
    Vehiculo, Mantenimiento, ConfiguracionSistema
)
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Crea datos iniciales para el sistema ACME Trans'

    def handle(self, *args, **options):
        self.stdout.write('Creando datos iniciales...')
        
        # Crear centros operacionales
        centros_data = [
            {
                'nombre': 'Centro Santiago',
                'direccion': 'Av. Libertador Bernardo O\'Higgins 1234',
                'ciudad': 'Santiago',
                'telefono': '+56 2 2234 5678',
                'responsable': 'Pedro Rojas',
                'capacidad_maxima': 25
            },
            {
                'nombre':