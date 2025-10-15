from django.db import models
from idosos.models import Idoso
from cuidadores.models import Cuidador

class Agendamento(models.Model):
    idoso = models.ForeignKey(Idoso, on_delete=models.CASCADE)
    cuidador = models.ForeignKey(Cuidador, on_delete=models.CASCADE)
    data = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[
        ('pendente', 'Pendente'),
        ('aceito', 'Aceito'),
        ('rejeitado', 'Rejeitado')
    ], default='pendente')
