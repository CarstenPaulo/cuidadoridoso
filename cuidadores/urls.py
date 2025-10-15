from django.urls import path
from . import views

app_name ='cuidadores'

urlpatterns = [
    # completar perfil
    path('completar_perfil/',views.completar_perfil, name='completar_perfil'),
    
    
    # lista de paineis do cuidador
    path('meus_ganhos/',views.meus_ganhos, name='meus_ganhos'),
    path('historico/',views.historico, name='historico'),
    path('perfil/',views.perfil, name='perfil'),
    path('agendamento/',views.agendamento, name='agendamento'),
    
    
    
    



]
