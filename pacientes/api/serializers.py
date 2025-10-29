from django.db import transaction
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from pacientes.models import Pacientes, Origen
from expedientes.models import Expediente

class PacientesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pacientes
        fields = '__all__'

    def validate(self, data):
        if data['nombre']:
            for n in data['nombre']:
                if n.isdigit():
                    raise serializers.ValidationError({'error':'el nombre no debe contener numeros'})
        return data

    @transaction.atomic
    def save(self):
        try:
            paciente = super().save()
            expediente = Expediente(paciente=paciente,)
            expediente.full_clean()  # Validar el modelo antes de guardarlo
            expediente.save()
            return expediente
        except ValidationError as e:
            # Manejar errores de validación de datos
            print("Error de validación:", e)
        except Exception as e:
            # Manejar otras excepciones
            print("Error:", e)

    @transaction.atomic
    def delete(self, **kwargs):
        try:
            instance = self.instance
            paciente_id = instance.id
            instance.delete()
            Expediente.objects.filter(paciente_id=paciente_id).delete()
        except Exception as e:
            # Manejar excepciones
            raise serializers.ValidationError("Error al eliminar el paciente y sus expedientes:", str(e))



class OrigenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Origen
        fields = ['id','entidad']



