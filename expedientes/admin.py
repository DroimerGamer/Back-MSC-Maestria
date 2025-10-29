from django.contrib import admin
from expedientes.models import *
# Register your models here.

@admin.register(Expediente)
class PostPacientes(admin.ModelAdmin):
    pass

@admin.register(Electrocardiograma)
class PostElectro(admin.ModelAdmin):
    pass

@admin.register(Hospital)
class PostHospital(admin.ModelAdmin):
    pass

@admin.register(Medicamentos)
class PostMedicamento(admin.ModelAdmin):
    pass


@admin.register(Ecocardiograma)
class PostEco(admin.ModelAdmin):
    pass

@admin.register(Holter)
class PostHolter(admin.ModelAdmin):
    pass

@admin.register(Procedimientos)
class PostProc(admin.ModelAdmin):
    pass

@admin.register(Sintomas)
class PostSintomas(admin.ModelAdmin):
    pass

@admin.register(Diagnostico)
class PostDiag(admin.ModelAdmin):
    pass

@admin.register(PruebaEsfuerzo)
class PostEsfuerzo(admin.ModelAdmin):
    pass

@admin.register(EstEF)
class PostEstEf(admin.ModelAdmin):
    pass






