from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

admin.site.site_header = 'Administración del portafolio'
admin.site.site_title = 'Portafolio'
admin.site.index_title = 'Contenido, mensajes y estadísticas'

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path('api/', include('apps.core.urls')),
    path('api/', include('apps.contact.urls')),
    path('api/', include('apps.analytics.urls')),
]

# Archivos públicos subidos desde el admin (imágenes de proyectos, foto)
if settings.FILES_IN_DATABASE:
    from apps.core.views import media_file

    urlpatterns.append(path(f'{settings.MEDIA_URL.strip("/")}/<path:name>', media_file))
elif settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
