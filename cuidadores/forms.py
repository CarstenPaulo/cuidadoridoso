# cuidadores/forms.py
from django import forms
from .models import Cuidador

class CuidadorForm(forms.ModelForm):
    class Meta:
        model = Cuidador
        fields = [
            # Dados pessoais
            'nome_completo', 'idade', 'sexo', 'cpf', 'profissao', 'telefone',
            'email','endereco', 'numero', 'bairro', 'cidade', 'estado', 'cep',
            
            # Contato Emergencia
            'nome_emergencia_1','contato_emergencia_1',
            'nome_emergencia_2','contato_emergencia_2',
            
            # Experiência profissional e cursos
            'anos_experiencia','experiencia','nome_curso_1',
            'foto_certificado_1','nome_curso_2','foto_certificado_2',
            
            # Dias
            'segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo',
            
            
            # Segurança e verificação, documenntos arquivos
            'foto_perfil','documento_identidade_frente','documento_identidade_trás',
            
            # diagnosticos
            'alzheimer','diabetes','dificuldade_locomocao','hipertensao',
            'parkinson','demencia','doenca_cardiaca','incontinencia_urinaria',
            'osteoporose','depressao',
            'valor_por_hora',
            
        ]

        widgets = {
            # Dados pessoais
            'nome_completo': forms.TextInput(attrs={'class': 'form-control'}),
            'sexo': forms.Select(attrs={'class': 'form-select'}),
            'idade': forms.NumberInput(attrs={'class': 'form-control', 'min': 2}),
            'cpf': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '000.000.000-00', 'id': 'cpf'}),
            'profissao': forms.Select(attrs={'class': 'form-select'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(00) 00000-0000', 'id': 'telefone'}),

            'email': forms.TextInput(attrs={'class': 'form-control'}),
            
            # Endereço
            'endereco': forms.TextInput(attrs={'class': 'form-control'}),
            'numero': forms.TextInput(attrs={'class': 'form-control'}),
            'bairro': forms.TextInput(attrs={'class': 'form-control'}),
            'cidade': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.TextInput(attrs={'class': 'form-control'}),
            'cep': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '00000-000', 'id': 'cep'}),
            
            # experiencia
            'anos_experiencia': forms.TextInput(attrs={'class': 'form-control'}),
            'experiencia': forms.Textarea(attrs={'class': 'form-control', 'rows': 7}),
            
            'nome_curso_1': forms.TextInput(attrs={'class': 'form-control'}),
            'foto_certificado_1': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            
            'nome_curso_2': forms.TextInput(attrs={'class': 'form-control'}),
            'foto_certificado_2': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            
            
            
            
            # contato de emergencia
            'nome_emergencia_1': forms.TextInput(attrs={'class': 'form-control'}),
            'contato_emergencia_1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(00) 00000-0000', 'id': 'fone'}),
            'nome_emergencia_2': forms.TextInput(attrs={'class': 'form-control'}),
            'contato_emergencia_2': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(00) 00000-0000', 'id': 'fone'}),
            
            # Checkboxes para dias da semana
            'segunda': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'terca': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'quarta': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'quinta': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'sexta': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'sabado': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'domingo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            
            
            # Upload de arquivos
            'foto_perfil': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'documento_identidade_frente': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'documento_identidade_trás': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            
            
            # valor
            'valor_por_hora': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '00,00'}),
            
            
            
            
            
            
            
             # Checkboxes para Especialidades
            'alzheimer': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'diabetes': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'dificuldade_locomocao': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'hipertensao': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'parkinson': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'doenca_cardiaca': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'incontinencia_urinaria': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'osteoporose': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'depressao': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
