from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    
    
    # site
    path('', include('website.urls')),
    
    
    # app
    path('contas/', include('contas.urls')),
    path('cuidadores/', include('cuidadores.urls')),
    path('idosos/', include('idosos.urls')),
    path('agendamentos/', include('agendamentos.urls')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


