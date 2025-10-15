from django.db import models
from time import timezone
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator



class Cuidador(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # Dados pessoais
    nome_completo = models.CharField(max_length=150,null=False)
    idade = models.CharField(max_length=2,null=False)
    email = models.CharField(max_length=150,null=False,default='')
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    cpf = models.CharField(max_length=15, unique=True,default='',null=False)
    profissao = models.CharField(max_length=100)
    
    PROFISSOES_CHOICES = [
    ('cuidador_idosos', 'Cuidador de Idosos'),
    ('tecnico_enfermagem', 'Técnico de Enfermagem'),
    ('enfermeiro', 'Enfermeiro'),
    ('acompanhante_terapeutico', 'Acompanhante Terapêutico'),
    ('auxiliar_enfermagem', 'Auxiliar de Enfermagem'),
    ('fisioterapeuta', 'Fisioterapeuta'),
    ('terapeuta_ocupacional', 'Terapeuta Ocupacional'),
    ('psicologo', 'Psicólogo'),
    ('nutricionista', 'Nutricionista'),
    ('massoterapeuta', 'Massoterapeuta'),
    ('Outro', 'Outro'),
    ]
    profissao = models.CharField(max_length=30, choices=PROFISSOES_CHOICES)


    telefone = models.CharField(max_length=20, blank=True, null=False)

    # Endereço
    endereco = models.CharField(max_length=255,default='',null=False)
    numero = models.CharField(max_length=10,default='',null=False)
    bairro = models.CharField(max_length=100,default='',null=False)
    cidade = models.CharField(max_length=100,default='',null=False)
    estado = models.CharField(max_length=50,default='',null=False)
    cep = models.CharField(max_length=15,default='',null=False)
    
    # Nome Emergencia
    nome_emergencia_1 = models.CharField(max_length=15,default='',null=False)
    contato_emergencia_1 = models.CharField(max_length=20, blank=True, null=False)
    
    nome_emergencia_2 = models.CharField(max_length=15,default='',blank=True,null=True)
    contato_emergencia_2 = models.CharField(max_length=20, blank=True, null=False)
    
    # Experiência profissional e cursos
    anos_experiencia = models.PositiveIntegerField(default=0, blank=False, null=False)
    experiencia = models.TextField(help_text="Descreva brevemente sua experiência como cuidador.")

    nome_curso_1 = models.CharField(max_length=15,default='',null=True,blank=True)
    foto_certificado_1 = models.FileField(upload_to='cuidadores/certificado/', blank=True, null=True,default='')
    
    nome_curso_2 = models.CharField(max_length=15,default='',null=True,blank=True)
    foto_certificado_2 = models.FileField(upload_to='cuidadores/certificado/', blank=True, null=True,default='')
    
    
    # Disponibilidade - dias da semana
    segunda = models.BooleanField(default=False)
    terca = models.BooleanField(default=False)
    quarta = models.BooleanField(default=False)
    quinta = models.BooleanField(default=False)
    sexta = models.BooleanField(default=False)
    sabado = models.BooleanField(default=False)
    domingo = models.BooleanField(default=False)
      

    # Segurança e verificação
    foto_perfil = models.ImageField(upload_to='cuidadores/perfil/', blank=False, null=False)
    documento_identidade_frente = models.FileField(upload_to='cuidadores/documentos/', blank=False, null=False,default='')
    documento_identidade_trás = models.FileField(upload_to='cuidadores/documentos/', blank=False, null=False,default='')
    
    is_verified = models.BooleanField(default=False, help_text="Verificado pela equipe administrativa.")
    data_cadastro = models.DateTimeField(auto_now_add=True)  # apenas auto_now_add

    # Valor por hora
    valor_por_hora = models.DecimalField(max_digits=6,decimal_places=2,default=0.00,blank=False, null=False)

    def __str__(self):
        return f"{self.nome_completo} ({self.user.username})"
    
    
    # especialidades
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


    class Meta:
        verbose_name = "Cuidador"
        verbose_name_plural = "Cuidadores"



