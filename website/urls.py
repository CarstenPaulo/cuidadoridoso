from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('',views.index, name='index'),
    path('sobre/',views.sobre, name='sobre'),
    path('lista_cuidadores/',views.lista_cuidadores, name='lista_cuidadores'),
    path('cursos/',views.cursos, name='cursos'),
    path('contato/',views.contato, name='contato'),
    
    
    
    path('perfil_cuidadores/<int:cuidador_id>/',views.perfil_cuidadores, name='perfil_cuidadores'),
    
    
    
    
]
