from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import AuthenticationForm

def acesso_negado(request):
    return render(request,'contas/acesso_negado.html')

def cadastrar(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.user_type == 'cuidador':
                return redirect('cuidadores:completar_perfil')
            else:
                return redirect('idosos:completar_perfil')
    else:
        form = CustomUserCreationForm()
    return render(request, 'contas/cadastrar.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                # Verifica se o perfil está completo
                if not user.profile_completed:
                    if user.user_type == 'cuidador':
                        return redirect('cuidadores:completar_perfil')
                    else:
                        return redirect('idosos:completar_perfil')
                # Se perfil completo, vai para a área do tipo de usuário
                if user.user_type == 'cuidador':
                    return redirect('cuidadores:perfil')
                else:
                    return redirect('idosos:perfil')
    else:
        form = AuthenticationForm()
    
    return render(request, 'contas/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('website:index')  