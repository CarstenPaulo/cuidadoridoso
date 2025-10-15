from django.db import models
from django.conf import settings
from django.utils import timezone



class Idoso(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # Dados pessoais
    nome_completo = models.CharField(max_length=150, null=False)
    idade = models.PositiveIntegerField(null=False)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    cpf = models.CharField(max_length=15, unique=True, null=False,default='')
    telefone = models.CharField(max_length=20, blank=True, null=False)
    email = models.EmailField(max_length=150, blank=True, null=True)
    
    # contato emergencia
    nome_emergencia_1 = models.CharField(max_length=150, blank=False, null=False,default='')
    telefone_emergencia_1 = models.CharField(max_length=150, blank=False, null=False,default='')
    tipo_parentesco_1  = models.CharField(max_length=150,blank=False,null=False,default='')
    
    nome_emergencia_2 = models.CharField(max_length=150, blank=True, null=True,default='')
    telefone_emergencia_2 = models.CharField(max_length=150, blank=True, null=True,default='')
    tipo_parentesco_2  = models.CharField(max_length=150, blank=True, null=True,default='')

    
    

    # Endereço
    endereco = models.CharField(max_length=255, null=False, default='')
    numero = models.CharField(max_length=10, null=False, default='')
    bairro = models.CharField(max_length=100, null=False, default='')
    cidade = models.CharField(max_length=100, null=False, default='')
    estado = models.CharField(max_length=50, null=False, default='')
    cep = models.CharField(max_length=15, null=False, default='')

    # Condições de saúde
    alzheimer = models.BooleanField(default=False)
    diabetes = models.BooleanField(default=False)
    dificuldade_locomocao = models.BooleanField(default=False)
    hipertensao = models.BooleanField(default=False)
    parkinson = models.BooleanField(default=False)
    demencia = models.BooleanField(default=False)
    doenca_cardiaca = models.BooleanField(default=False)
    incontinencia_urinaria = models.BooleanField(default=False)
    osteoporose = models.BooleanField(default=False)
    depressao = models.BooleanField(default=False)

    # Necessidades adicionais
    observacoes_saude = models.TextField(blank=True, help_text="Informações adicionais sobre a saúde do idoso.")
    medicamentos = models.TextField(blank=True, help_text="Liste os medicamentos que o idoso utiliza.")
    alergias = models.TextField(blank=True, help_text="Informe alergias conhecidas.")


    # Documentos e fotos (opcional)
    foto_perfil = models.ImageField(upload_to='idosos/fotos/', blank=True, null=True)
    documento_identidade_frente = models.FileField(upload_to='idosos/documentos/', blank=True, null=True)
    documento_identidade_tras = models.FileField(upload_to='idosos/documentos/', blank=True, null=True)
    

    # Segurança e verificação
    is_verified = models.BooleanField(default=False, help_text="Verificado pela equipe administrativa.")
    data_cadastro = models.DateTimeField(auto_now_add=True)  # apenas auto_now_add


    def __str__(self):
        return f"{self.nome_completo} ({self.user.username})"

    class Meta:
        verbose_name = "Idoso"
        verbose_name_plural = "Idosos"
