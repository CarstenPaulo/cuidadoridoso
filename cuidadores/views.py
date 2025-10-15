from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import CuidadorForm
from .models import Cuidador


# completar perfil
@login_required
def completar_perfil(request):
    user = request.user
    if user.user_type != 'cuidador':
        messages.error(request, "Você não tem permissão para acessar essa página.")
        return redirect('contas:acesso_negado')
    try:
        cuidador = Cuidador.objects.get(user=user)
        form = CuidadorForm(request.POST or None, request.FILES or None, instance=cuidador)
    except Cuidador.DoesNotExist:
        cuidador = None
        form = CuidadorForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and user.user_type != 'cuidador':
        if form.is_valid():
            cuidador = form.save(commit=False)
            cuidador.user = user
            cuidador.is_verified = False
            cuidador.save()

            # debug
            print("✅ Cuidador salvo com sucesso:", cuidador)
            return redirect('cuidadores:perfil')
        else:
            # mostra erros no terminal e no front
            print("❌ Erros no formulário:", form.errors)
            messages.error(request, "Erro ao salvar o perfil. Verifique os campos abaixo.")
    return render(request, 'cuidadores/completar_perfil.html', {'form': form})


# paineis dos cuidadores
@login_required
def perfil(request):
    user = request.user
    # Verifica se o perfil está completo
    if not user.profile_completed:
        return redirect('cuidadores:completar_perfil')

    # Busca o cuidador vinculado ao usuário
    cuidador = Cuidador.objects.filter(user=user).first()

    if not cuidador:
        # Se por algum motivo não tiver perfil de cuidador
        return redirect('contas:acesso_negado')  # ou uma página de erro

    return render(request, 'cuidadores/perfil.html', {'cuidador': cuidador})



def agendamento(request):
    return render(request,'cuidadores/agendamento.html')

def meus_ganhos(request):
    return render(request,'cuidadores/meus_ganhos.html')

def historico(request):
    return render(request,'cuidadores/historico.html')

