from django.urls import path
from . import views

app_name = 'idosos'

urlpatterns = [
    # completar perfil
    path('completar_perfil/',views.completar_perfil, name='completar_perfil'),
    
    
    # lista de paineis do cuidador
    path('meus_pagamentos/',views.meus_pagamentos, name='meus_pagamentos'),
    path('historico/',views.historico, name='historico'),
    path('perfil/',views.perfil, name='perfil'),
    path('agendamento/',views.agendamento, name='agendamento'),
]
