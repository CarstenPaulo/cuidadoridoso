from django.urls import path
from . import views

app_name = 'contas'

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    # login
    path('login/', views.login_view, name='login'),
    # logout
    path('logout/', views.logout_view, name='logout'),
    # acesso_negado
    path('acesso_negado/', views.acesso_negado, name='acesso_negado'),
    
]
