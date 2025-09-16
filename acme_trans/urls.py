"""
URL Configuration for ACME Trans Management System
Sistema de Gestión de Mantenimiento de Flota
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Main application - SOLO UNA VEZ
    path('dashboard/', include('flota.urls')),
    
    # Root redirect to dashboard
    path('', RedirectView.as_view(url='/dashboard/', permanent=True)),
    
    # Uncomment these when you create the apps:
    # path('api/', include('flota.api_urls')),
    # path('usuarios/', include('usuarios.urls')),
    # path('reportes/', include('reportes.urls')),
]

# Static and media files handling in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "ACME Trans - Administración"
admin.site.site_title = "ACME Trans Admin"
admin.site.index_title = "Sistema de Gestión de Flota"