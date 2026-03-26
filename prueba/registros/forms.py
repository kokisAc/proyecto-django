from django import forms
from django.forms import ModelForm, ClearableFileInput
from .models import ComentarioContacto, Archivos

class ComentarioContactoForm(forms.ModelForm):
    class Meta:
        model = ComentarioContacto
        fields = ['usuario','mensaje']

class CustomClearableFileInput(ClearableFileInput):
    template_with_clear = '<br> <labelfor="%(clear_checkbox_id)s">%(clear_checkbox_label)s</label> %(clear)s'

class FormArchivos(ModelForm):
    class Meta:
        model = Archivos
        fields = ('titulo', 'descripcion', 'archivo')
        widgets = {
            'archivo': CustomClearableFileInput
        }