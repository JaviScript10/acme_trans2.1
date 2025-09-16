from django import forms
from django.core.exceptions import ValidationError
from .models import Vehiculo, Mantenimiento, AlertaMantenimiento, CentroOperacional, TipoMantenimiento, Proveedor

class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = [
            'patente', 'marca', 'modelo', 'año', 'tipo_vehiculo', 
            'estado', 'kilometraje_actual', 'fecha_compra', 'valor_compra',
            'centro_operacion', 'combustible', 'capacidad_carga',
            'numero_chasis', 'numero_motor', 'observaciones'
        ]
        widgets = {
            'patente': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'XX-XX-XX'}),
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'año': forms.NumberInput(attrs={'class': 'form-control', 'min': 1990, 'max': 2030}),
            'tipo_vehiculo': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'kilometraje_actual': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'fecha_compra': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'valor_compra': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'centro_operacion': forms.Select(attrs={'class': 'form-control'}),
            'combustible': forms.TextInput(attrs={'class': 'form-control'}),
            'capacidad_carga': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'numero_chasis': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_motor': forms.TextInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'patente': 'Patente',
            'marca': 'Marca',
            'modelo': 'Modelo',
            'año': 'Año',
            'tipo_vehiculo': 'Tipo de Vehículo',
            'estado': 'Estado',
            'kilometraje_actual': 'Kilometraje Actual',
            'fecha_compra': 'Fecha de Compra',
            'valor_compra': 'Valor de Compra (CLP)',
            'centro_operacion': 'Centro de Operación',
            'combustible': 'Tipo de Combustible',
            'capacidad_carga': 'Capacidad de Carga (toneladas)',
            'numero_chasis': 'Número de Chasis',
            'numero_motor': 'Número de Motor',
            'observaciones': 'Observaciones',
        }
    
    def clean_patente(self):
        patente = self.cleaned_data['patente'].upper()
        if len(patente) < 6:
            raise ValidationError('La patente debe tener al menos 6 caracteres')
        return patente
    
    def clean_año(self):
        año = self.cleaned_data['año']
        if año < 1990 or año > 2030:
            raise ValidationError('El año debe estar entre 1990 y 2030')
        return año

class MantenimientoForm(forms.ModelForm):
    class Meta:
        model = Mantenimiento
        fields = [
            'vehiculo', 'tipo_mantenimiento', 'proveedor', 'tipo',
            'estado', 'fecha_programada', 'fecha_realizacion',
            'kilometraje_programado', 'kilometraje_realizacion',
            'costo_estimado', 'costo_real', 'descripcion', 'observaciones'
        ]
        widgets = {
            'vehiculo': forms.Select(attrs={'class': 'form-control'}),
            'tipo_mantenimiento': forms.Select(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'fecha_programada': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_realizacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'kilometraje_programado': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'kilometraje_realizacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'costo_estimado': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'costo_real': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
        labels = {
            'vehiculo': 'Vehículo',
            'tipo_mantenimiento': 'Tipo de Mantenimiento',
            'proveedor': 'Proveedor',
            'tipo': 'Tipo',
            'estado': 'Estado',
            'fecha_programada': 'Fecha Programada',
            'fecha_realizacion': 'Fecha de Realización',
            'kilometraje_programado': 'Kilometraje Programado',
            'kilometraje_realizacion': 'Kilometraje de Realización',
            'costo_estimado': 'Costo Estimado (CLP)',
            'costo_real': 'Costo Real (CLP)',
            'descripcion': 'Descripción',
            'observaciones': 'Observaciones',
        }
    
    def clean(self):
        cleaned_data = super().clean()
        fecha_programada = cleaned_data.get('fecha_programada')
        fecha_realizacion = cleaned_data.get('fecha_realizacion')
        
        if fecha_realizacion and fecha_programada:
            if fecha_realizacion < fecha_programada:
                raise ValidationError('La fecha de realización no puede ser anterior a la fecha programada')
        
        return cleaned_data

class AlertaForm(forms.ModelForm):
    class Meta:
        model = AlertaMantenimiento
        fields = [
            'vehiculo', 'mantenimiento', 'tipo_alerta', 'nivel',
            'titulo', 'mensaje', 'usuario_asignado'
        ]
        widgets = {
            'vehiculo': forms.Select(attrs={'class': 'form-control'}),
            'mantenimiento': forms.Select(attrs={'class': 'form-control'}),
            'tipo_alerta': forms.Select(attrs={'class': 'form-control'}),
            'nivel': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'mensaje': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'usuario_asignado': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'vehiculo': 'Vehículo',
            'mantenimiento': 'Mantenimiento Relacionado',
            'tipo_alerta': 'Tipo de Alerta',
            'nivel': 'Nivel de Importancia',
            'titulo': 'Título',
            'mensaje': 'Mensaje',
            'usuario_asignado': 'Usuario Asignado',
        }

class CentroOperacionalForm(forms.ModelForm):
    class Meta:
        model = CentroOperacional
        fields = ['nombre', 'direccion', 'ciudad', 'telefono', 'responsable', 'capacidad_maxima']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'responsable': forms.TextInput(attrs={'class': 'form-control'}),
            'capacidad_maxima': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

class TipoMantenimientoForm(forms.ModelForm):
    class Meta:
        model = TipoMantenimiento
        fields = ['nombre', 'descripcion', 'frecuencia_km', 'costo_estimado', 'tiempo_estimado_horas', 'es_preventivo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'frecuencia_km': forms.NumberInput(attrs={'class': 'form-control', 'min': 100}),
            'costo_estimado': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'tiempo_estimado_horas': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'es_preventivo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['nombre', 'rut', 'direccion', 'telefono', 'email', 'contacto_principal', 'especialidad']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'XX.XXX.XXX-X'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'contacto_principal': forms.TextInput(attrs={'class': 'form-control'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control'}),
        }

# Formularios de búsqueda y filtros
class VehiculoFiltroForm(forms.Form):
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Buscar por patente, marca o modelo...'
        })
    )
    centro = forms.ModelChoiceField(
        queryset=CentroOperacional.objects.filter(activo=True),
        required=False,
        empty_label="Todos los centros",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    estado = forms.ChoiceField(
        choices=[('', 'Todos los estados')] + Vehiculo.ESTADO_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    tipo_vehiculo = forms.ChoiceField(
        choices=[('', 'Todos los tipos')] + Vehiculo.TIPO_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

class MantenimientoFiltroForm(forms.Form):
    vehiculo_search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Buscar vehículo por patente...'
        })
    )
    estado = forms.ChoiceField(
        choices=[('', 'Todos los estados')] + Mantenimiento.ESTADO_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    tipo = forms.ChoiceField(
        choices=[('', 'Todos los tipos')] + Mantenimiento.TIPO_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    fecha_desde = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    fecha_hasta = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )

class ReporteForm(forms.Form):
    TIPO_REPORTE_CHOICES = [
        ('operacional', 'Reporte Operacional'),
        ('financiero', 'Análisis Financiero'),
        ('mantenimientos', 'Reporte de Mantenimientos'),
        ('vehiculos', 'Estado de Vehículos'),
    ]
    
    tipo_reporte = forms.ChoiceField(
        choices=TIPO_REPORTE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    fecha_desde = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    fecha_hasta = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    centro_operacional = forms.ModelChoiceField(
        queryset=CentroOperacional.objects.filter(activo=True),
        required=False,
        empty_label="Todos los centros",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    incluir_costos = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )