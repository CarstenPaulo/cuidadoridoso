from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import IdososForm
from .models import Idoso

# completar perfil
@login_required
def completar_perfil(request):
    user = request.user

    # 🚫 Bloqueia se o usuário não for um idoso
    if user.user_type != 'idoso':
        messages.error(request, "Você não tem permissão para acessar essa página.")
        return redirect('contas:acesso_negado')

    try:
        idoso = Idoso.objects.get(user=user)
        form = IdososForm(request.POST or None, request.FILES or None, instance=idoso)
    except Idoso.DoesNotExist:
        idoso = None
        form = IdososForm(request.POST or None, request.FILES or None)

    if request.method == 'POST':
        if form.is_valid():
            idoso = form.save(commit=False)
            idoso.user = user
            idoso.is_verified = False
            idoso.save()

            # debug
            print("✅ Idoso salvo com sucesso:", idoso)

            if hasattr(user, 'profile_completed'):
                user.profile_completed = True
                user.save()

            return redirect('idosos:perfil')
        else:
            print("❌ Erros no formulário:", form.errors)
            messages.error(request, "Erro ao salvar o perfil. Verifique os campos abaixo.")

    return render(request, 'idosos/completar_perfil.html', {'form': form})

# painel 
# paineis dos cuidadores

@login_required
def perfil(request):
    user = request.user
    # Verifica se o perfil está completo
    if not user.profile_completed:
        return redirect('idosos:completar_perfil')

    # Busca o cuidador vinculado ao usuário
    cuidador = Idoso.objects.filter(user=user).first()

    if not cuidador:
        # Se por algum motivo não tiver perfil de cuidador
        return redirect('contas:acesso_negado')  # ou uma página de erro

    return render(request, 'idosos/perfil.html', {'cuidador': cuidador})



def agendamento(request):
    return render(request,'idosos/agendamento.html')

def meus_pagamentos(request):
    return render(request,'idosos/meus_pagamentos.html')

def historico(request):
    return render(request,'idosos/historico.html')
