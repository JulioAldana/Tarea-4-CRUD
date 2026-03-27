from django import forms
from .models import Alumno, Catedratico, Curso, AsignacionCurso, InscripcionAlumno, Nota

class AlumnoForm(forms.ModelForm):
    class Meta:
        model  = Alumno
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'gender',
            'birth_date',
            'is_active',
        ]
        # id → auto, no se incluye
        # enrolled_at → auto_now_add=True, no se incluye

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Apellido'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Teléfono (opcional)'
            }),
            'gender': forms.Select(
                choices=[('', '-- Seleccionar --'), ('M', 'Masculino'), ('F', 'Femenino')],
                attrs={'class': 'form-select'}
            ),
            'birth_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

#catedratico

class CatedraticoForm(forms.ModelForm):
    class Meta:
        model = Catedratico
        fields = ['nombres', 'apellidos', 'correo', 'telefono', 'activo']

        widgets = {
            'nombres': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombres'
            }),
            'apellidos': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Apellidos'
            }),
            'correo': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Teléfono (opcional)'
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

#curso

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'codigo', 'creditos', 'activo']

        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del curso'
            }),
            'codigo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código (ej: PROG3)'
            }),
            'creditos': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

#Asignaicon Curso

class AsignacionCursoForm(forms.ModelForm):
    class Meta:
        model = AsignacionCurso
        fields = ['curso', 'catedratico', 'horario', 'aula', 'activo']

        widgets = {
            'curso': forms.Select(attrs={'class': 'form-select'}),
            'catedratico': forms.Select(attrs={'class': 'form-select'}),
            'horario': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Lun-Mie 18:00-20:00'
            }),
            'aula': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Aula (opcional)'
            }),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

#Inscripcion

class InscripcionAlumnoForm(forms.ModelForm):
    class Meta:
        model = InscripcionAlumno
        fields = ['alumno', 'asignacion']
        widgets = {
            'alumno': forms.Select(attrs={'class': 'form-select'}),
            'asignacion': forms.Select(attrs={'class': 'form-select'}),
        }

#Nota

class NotaForm(forms.ModelForm):
    class Meta:
        model = Nota
        fields = ['nota']
        widgets = {
            'nota': forms.Select(attrs={'class': 'form-select'}),

        }