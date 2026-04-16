from django import forms
from .models import Solicitud


class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        fields = [
            "nombre_solicitante",
            "documento_identidad",
            "correo_electronico",
            "telefono",
            "tipo_solicitud",
            "asunto",
            "descripcion",
            "fecha_solicitud",
            "archivo_adjunto",
        ]
        widgets = {
            "fecha_solicitud": forms.DateInput(attrs={"type": "date"}),
            "descripcion": forms.Textarea(attrs={"rows": 5}),
        }
        labels = {
            "nombre_solicitante": "Nombre del solicitante",
            "documento_identidad": "Documento de identidad",
            "correo_electronico": "Correo electrónico",
            "telefono": "Teléfono",
            "tipo_solicitud": "Tipo de solicitud",
            "asunto": "Asunto",
            "descripcion": "Descripción",
            "fecha_solicitud": "Fecha de solicitud",
            "archivo_adjunto": "Archivo adjunto (opcional)",
        }
