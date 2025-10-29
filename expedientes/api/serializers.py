from rest_framework import serializers
from expedientes.models import *
from pacientes.models import Pacientes

class HospitalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = '__all__'
class MedicamentosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicamentos
        fields = '__all__'

class ExpedienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expediente
        fields = '__all__'


class ImagenElectrocardiogramaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenElectrocardiograma
        fields = ['id', 'imagen']

class ElectroSerializer(serializers.ModelSerializer):
    imagenes = ImagenElectrocardiogramaSerializer(many=True, read_only=True)
    imagenes_upload = serializers.ListField(
        child=serializers.FileField(write_only=True), write_only=True, required=False
    )

    class Meta:
        model = Electrocardiograma
        fields = [
            'id', 'expediente', 'edad', 'fc', 'qrs', 'pr', 'qt_dii', 'qtc_dii',
            'tpe_v4', 'tpec_v4', 'tpecqtc', 't_normal', 'st_normal', 'qt_mas_prolong',
            'cual_deriv', 'observaciones', 'fecha', 'imagenes', 'imagenes_upload'
        ]

    def create(self, validated_data):
        imagenes_data = validated_data.pop('imagenes_upload', [])
        electrocardiograma = Electrocardiograma.objects.create(**validated_data)
        for imagen_data in imagenes_data:
            ImagenElectrocardiograma.objects.create(electrocardiograma=electrocardiograma, imagen=imagen_data)
        return electrocardiograma

    def update(self, instance, validated_data):
        # Extraer imágenes del validated_data si están presentes
        imagenes_data = validated_data.pop('imagenes_upload', None)

        # Actualizar la instancia del electrocardiograma con los demás datos validados
        instance = super().update(instance, validated_data)

        # Si no se envía ningún archivo (imagenes_data es None o una lista vacía), eliminar todas las imágenes asociadas
        if imagenes_data is None or not imagenes_data:
            ImagenElectrocardiograma.objects.filter(electrocardiograma=instance).delete()
        else:
            # Verificar si imagenes_data contiene archivos válidos
            if isinstance(imagenes_data, list) and all(hasattr(img, 'file') for img in imagenes_data):
                # Eliminar las imágenes asociadas a esta instancia de electrocardiograma
                ImagenElectrocardiograma.objects.filter(electrocardiograma=instance).delete()
                # Crear las nuevas imágenes
                for img_data in imagenes_data:
                    ImagenElectrocardiograma.objects.create(electrocardiograma=instance, imagen=img_data)
            else:
                raise ValidationError("The submitted data was not a file. Check the encoding type on the form.")

        return instance


class EcoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ecocardiograma
        fields = '__all__'

class HolterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Holter
        fields = '__all__'

class ProcedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Procedimientos
        fields = '__all__'

class SintomasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sintomas
        fields = '__all__'

class DiagnosticoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diagnostico
        fields = '__all__'

class PruebaEsfuerzoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PruebaEsfuerzo
        fields = '__all__'

class EstEFSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstEF
        fields = '__all__'

class PrediccionmscSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediccionmsc
        fields = '__all__'

class PacientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pacientes
        fields = ['sexo']

class ExpedSerializer(serializers.ModelSerializer):
    paciente = PacientSerializer(source='paciente', many=True)
    class Meta:
        model = Expediente
        fields = ['idinterno']

class ElectrocarSerializer(serializers.ModelSerializer):
    expedientes = ExpedSerializer(source='expediente', many=True)
    class Meta:
        model = Electrocardiograma
        fields = ['qtc_dii', 'fc']


class PacienteDetalleSerializer(serializers.ModelSerializer):
    sexo = serializers.CharField(source='paciente.sexo')
    fc = serializers.CharField(source='electrocardiograma.fc')

    class Meta:
        model = Expediente
        fields = ['sexo','fc']

class PacientSerializer(serializers.ModelSerializer):
    qtc_dii = serializers.SerializerMethodField()
    fc = serializers.SerializerMethodField()

    class Meta:
        model = Pacientes
        fields = ['qtc_dii', 'fc']

    def get_qtc_dii(self, obj):
        try:
            electrocardiograma = Electrocardiograma.objects.get(expediente__paciente=obj)
            return electrocardiograma.qtc_dii
        except Electrocardiograma.DoesNotExist:
            return None

    def get_fc(self, obj):
        try:
            electrocardiograma = Electrocardiograma.objects.get(expediente__paciente=obj)
            return electrocardiograma.fc
        except Electrocardiograma.DoesNotExist:
            return None


class PacienSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pacientes
        fields = []  # No especificas campos aquí ya que no quieres ningún campo en la salida JSON

    def to_representation(self, instance):
        electrocardiogramas = Electrocardiograma.objects.filter(expediente__paciente=instance)
        return [{"qtc_dii": e.qtc_dii, "fc": e.fc} for e in electrocardiogramas]


