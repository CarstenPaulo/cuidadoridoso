from django.shortcuts import render,get_object_or_404
from cuidadores.models import Cuidador

# listando cuidadores no index
def index(request):
    cuidadores_verificados = Cuidador.objects.filter(is_verified=True)
    context = {
        'cuidadores_verificados':cuidadores_verificados,
    }
    return render(request,'index.html',context)

# perfil cuidador ao clicar
def perfil_cuidadores(request,cuidador_id):
    cuidador_verificados = get_object_or_404(Cuidador, id=cuidador_id)
    context = {
        'cuidador_verificado':cuidador_verificados
    }
    return render(request,'perfil_cuidadores.html',context)





def sobre(request):
    return render(request,'sobre.html')



def lista_cuidadores(request):
    cuidadores_verificados = Cuidador.objects.filter(is_verified=True)
    context = {
        'cuidadores_verificados':cuidadores_verificados,
    }
    return render(request,'lista_cuidadores.html',context)


def cursos(request):
    return render(request,'cursos.html')


def contato(request):
    return render(request,'contato.html')





