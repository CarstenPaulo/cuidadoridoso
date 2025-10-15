# cuidadores/forms.py
from django import forms
from .models import Idoso

class IdososForm(forms.ModelForm):
    class Meta:
        model = Idoso
        fields = [
            'nome_completo', 'idade', 'sexo', 'cpf', 'telefone',
            'email','endereco', 'numero', 'bairro', 'cidade', 'estado', 'cep',
            'foto_perfil', 'documento_identidade_frente','documento_identidade_tras',
            
            'nome_emergencia_1','telefone_emergencia_1','tipo_parentesco_1',
            'nome_emergencia_2','telefone_emergencia_2','tipo_parentesco_2',
            
            'alzheimer','diabetes','dificuldade_locomocao','hipertensao',
            'parkinson','demencia','doenca_cardiaca','incontinencia_urinaria',
            'osteoporose','depressao',
            
            'observacoes_saude','medicamentos','alergias'
            
        ]

        widgets = {
            'nome_completo': forms.TextInput(attrs={'class': 'form-control'}),
            'sexo': forms.Select(attrs={'class': 'form-select'}),
            'idade': forms.NumberInput(attrs={'class': 'form-control', 'min': 18}),
            'cpf': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '000.000.000-00', 'id': 'cpf'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control','placeholder': '(00) 00000-0000','id': 'telefone'}),
            'email': forms.TextInput(attrs={'class': 'form-control'}),
            'endereco': forms.TextInput(attrs={'class': 'form-control'}),
            'numero': forms.TextInput(attrs={'class': 'form-control'}),
            'bairro': forms.TextInput(attrs={'class': 'form-control'}),
            'cidade': forms.TextInput(attrs={'class': 'form-control'}),
            'estado': forms.TextInput(attrs={'class': 'form-control'}),
            'cep': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '00000-000', 'id': 'cep'}),
            
            
            # dados emergencia
            'nome_emergencia_1': forms.TextInput(attrs={'class': 'form-control'}),
            'telefone_emergencia_1': forms.TextInput(attrs={'class': 'form-control','placeholder': '(00) 00000-0000','id': 'telefone'}),

            'tipo_parentesco_1': forms.TextInput(attrs={'class': 'form-control'}),
            
            'nome_emergencia_2': forms.TextInput(attrs={'class': 'form-control'}),
            'telefone_emergencia_2': forms.TextInput(attrs={'class': 'form-control','placeholder': '(00) 00000-0000','id': 'telefone'}),
            'tipo_parentesco_2': forms.TextInput(attrs={'class': 'form-control'}),


            # dados do cuidador
            'observacoes_saude': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'medicamentos': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'alergias': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            
            # Upload de arquivos
            'foto_perfil': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'documento_identidade_frente': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'documento_identidade_tras': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            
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
