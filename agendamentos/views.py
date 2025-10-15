from django.shortcuts import render

# Create your views here.
def agendamentos(request):
    return render(request,'agendamentos.html')