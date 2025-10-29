from django.contrib import admin
from pacientes.models import Pacientes, Origen

@admin.register(Pacientes)
class PostPacientes(admin.ModelAdmin):
    list_display = ['nombre','apellidos','edad_diag','fecha_nac']

@admin.register(Origen)
class PostOrigen(admin.ModelAdmin):
    list_display = ['id','entidad']
