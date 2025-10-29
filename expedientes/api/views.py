from rest_framework.generics import ListAPIView
from rest_framework.viewsets import ModelViewSet
from expedientes.models import Expediente, Hospital
from django.http import JsonResponse
from expedientes.api.serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.decorators import action

from bib.prediccion import Prediccion as pred
import joblib
import json
import skfuzzy as fuzz
import skfuzzy.control as ctrl

class ExpedienteApiViewSet(ModelViewSet):
    serializer_class = ExpedienteSerializer
    queryset = Expediente.objects.all()

    def get_queryset(self):
        usuario_id = self.kwargs.get('pk')  # Obtener el ID del usuario de los argumentos de la URL
        return Expediente.objects.filter(paciente_id=usuario_id)

class PacientesDetallesAPIView(generics.ListAPIView):
    queryset = Expediente.objects.select_related('paciente')
    serializer_class = PacienteDetalleSerializer

class HospitalApiViewSet(ModelViewSet):
    serializer_class = HospitalSerializer
    queryset = Hospital.objects.all()

class MedicamentosApiViewSet(ModelViewSet):
    serializer_class = MedicamentosSerializer
    queryset = Medicamentos.objects.all()
class ElectroApiViewSet(ModelViewSet):
    serializer_class = ElectroSerializer
    queryset = Electrocardiograma.objects.all()

class ImagenElectroApiViewSet(ModelViewSet):
    serializer_class = ImagenElectrocardiogramaSerializer
    queryset = ImagenElectrocardiograma.objects.all()

class EcoApiViewSet(ModelViewSet):
    serializer_class = EcoSerializer
    queryset = Ecocardiograma.objects.all()

class HolterApiViewSet(ModelViewSet):
    serializer_class = HolterSerializer
    queryset = Holter.objects.all()

class ProcedApiViewSet(ModelViewSet):
    serializer_class = ProcedSerializer
    queryset = Procedimientos.objects.all()

class SintomasApiViewSet(ModelViewSet):
    serializer_class = SintomasSerializer
    queryset = Sintomas.objects.all()

class SintomasPorExpediente(ModelViewSet):
    serializer_class = SintomasSerializer
    queryset = Sintomas.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Sintomas.objects.filter(idexpediente_id=id_expediente)

class DiagnostivoApiViewSet(ModelViewSet):
    serializer_class = DiagnosticoSerializer
    queryset = Diagnostico.objects.all()

class DiagnosticoPorExpediente(ModelViewSet):
    serializer_class = DiagnosticoSerializer
    queryset = Diagnostico.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Diagnostico.objects.filter(expediente_id=id_expediente)


class PruebaEsfuerzoApiViewSet(ModelViewSet):
    serializer_class = PruebaEsfuerzoSerializer
    queryset = PruebaEsfuerzo.objects.all()

class EstEfApiViewSet(ModelViewSet):
    serializer_class = EstEFSerializer
    queryset = EstEF.objects.all()

class PrediccionesApiViewSet(ModelViewSet):
    serializer_class = PrediccionmscSerializer
    queryset = Prediccionmsc.objects.all()



class PrediccionesPorExpediente(ModelViewSet):
    serializer_class = PrediccionmscSerializer
    queryset = Prediccionmsc.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Prediccionmsc.objects.filter(expediente_id=id_expediente)

class ElectroPorExpediente(ModelViewSet):
    serializer_class = ElectroSerializer
    queryset = Electrocardiograma.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Electrocardiograma.objects.filter(expediente_id=id_expediente)


class PrediccionmscCountView(APIView):
    def get(self, request, *args, **kwargs):
        total = Prediccionmsc.objects.count()
        return Response({'total': total})

class HolterCountView(APIView):
    def get(self, request, *args, **kwargs):
        total = Holter.objects.count()
        return Response({'total': total})

class ElectrocardiogramaCountView(APIView):
    def get(self, request, *args, **kwargs):
        total = Electrocardiograma.objects.count()
        return Response({'total': total})
class PrediccionApiViewSet(APIView):
    def post(self, request):
        errores = validar_datos(request)
        if errores:
            return Response(status=status.HTTP_406_NOT_ACCEPTABLE, data=errores)
        else:
           # model = joblib.load('bib/model_12m.model')
            edad = request.data.get('edad')
            fc = request.data.get('fc')
            qtc = request.data.get('qtc')
            brugada = int(request.data.get('pbrugada') == True)
            av = int(request.data.get('avofv') == True)
            sincope = int(request.data.get('sincope') == True)
            aupulso = int(request.data.get('aupulso') == True)
            ejercicio = int(request.data.get('ejercicio') == True)
            sobresalto = int(request.data.get('sobresalto') == True)
            mutacion = int(request.data.get('mutacion') == True)
            historiamsc = int(request.data.get('historiamsc') == True)
            arritmia = int(request.data.get('arritmia') == True)
            reanimacion = int(request.data.get('reanimacion') == True)
            histofammsc = int(request.data.get('histofammsc') == True)
            histenfmsc = int(request.data.get('histenfmsc') == True)
            enfmsc = int(request.data.get('enfmsc') == True)

            if edad == 1:
                model = joblib.load('bib/model_12m.model')
            if (edad == 2):
                model = joblib.load('bib/model_18m.model')
                print(edad)
            if (edad == 3):
                model = joblib.load('bib/model_2a.model')
                print(edad)
            if (edad == 4):
                model = joblib.load('bib/model_3a.model')
            if (edad == 5):
                model = joblib.load('bib/model_4a.model')
            if (edad == 6):
                model = joblib.load('bib/model_6a.model')
            if (edad == 7):
                model = joblib.load('bib/model_8a.model')
            if (edad == 8):
                model = joblib.load('bib/model_12a.model')
            if (edad == 9):
                model = joblib.load('bib/model_15a.model')
                print('model9')

            model.input['frecar'] = int(fc)
            model.input['qtc'] = int(qtc)
            model.input['brugada'] = brugada
            model.input['av'] = av
            model.compute()
            prediccionEcg = model.output['mscrisk']
            p = pred()
            p.setSincope(int(sincope))
            p.setRiskEcg(int(prediccionEcg))
            p.setAusenciaPulso(int(aupulso))
            p.setReanimacion(int(reanimacion))
            p.setArritmia(int(arritmia))
            p.setHistoriaFamMsc(int(histofammsc))
            p.setHistoriaEnf(int(historiamsc))
            p.setDiagEnfAsoc(int(enfmsc))
            p.setActividadFisica(int(ejercicio))
            p.setEventoSobresaldo(int(sobresalto))
            p.setMGenetica(int(mutacion))
            p.setHistorialPMsc(int(histenfmsc))
            print(p.getPrediccion().input)
            p.getPrediccion().compute()
            diagnostico = p.getPrediccion().output['diagnostico']
            # generamos json
            data = {
                'edad': edad, 'riskecg': prediccionEcg, 'fc': fc, 'qtc': qtc, 'brugada': brugada, 'av': av,
                'sincope': sincope, 'aupulso': aupulso, 'ejercicio': ejercicio, 'sobresalto': sobresalto,
                'mutacion': mutacion, 'historiamsc': historiamsc, 'reanimacion': reanimacion,
                'histofammsc': histofammsc, 'histenfmsc': histenfmsc, 'enfms': enfmsc, 'arritmia': arritmia,
                'diagnostico': diagnostico
            }
            response = JsonResponse(data, status=status.HTTP_200_OK)
            return response
            # enviamos respuesta

# Generar predicción
class PredApiViewSet(APIView):
    def post(self, request):
        errores = validar_datos(request)
        if errores:
            return Response(status=status.HTTP_406_NOT_ACCEPTABLE, data=errores)
        else:
            edad = request.data.get('edad')
            fc = request.data.get('fc')
            qtc = request.data.get('qtc')
            brugada = int(request.data.get('pbrugada') == True)
            av = int(request.data.get('avofv') == True)
            sincope = int(request.data.get('sincope') == True)
            aupulso = int(request.data.get('aupulso') == True)
            ejercicio = int(request.data.get('ejercicio') == True)
            sobresalto = int(request.data.get('sobresalto') == True)
            mutacion = int(request.data.get('mutacion') == True)
            historiamsc = int(request.data.get('historiamsc') == True)
            arritmia = int(request.data.get('arritmia') == True)
            reanimacion = int(request.data.get('reanimacion') == True)
            histofammsc = int(request.data.get('histofammsc') == True)
            histenfmsc = int(request.data.get('histenfmsc') == True)
            enfmsc = int(request.data.get('enfmsc') == True)

            if edad == 1:
                model = joblib.load('bib/model_12m.model')
            if (edad == 2):
                model = joblib.load('bib/model_18m.model')
            if (edad == 3):
                model = joblib.load('bib/model_2a.model')
            if (edad == 4):
                model = joblib.load('bib/model_3a.model')
            if (edad == 5):
                model = joblib.load('bib/model_4a.model')
            if (edad == 6):
                model = joblib.load('bib/model_6a.model')
            if (edad == 7):
                model = joblib.load('bib/model_8a.model')
            if (edad == 8):
                model = joblib.load('bib/model_12a.model')
            if (edad == 9):
                model = joblib.load('bib/model_15a.model')

            model.input['frecar'] = int(fc)
            model.input['qtc'] = int(qtc)
            model.input['brugada'] = brugada
            model.input['av'] = av
            model.compute()
            prediccionEcg = model.output['mscrisk']
            #modelo general
            general = joblib.load('bib/general.model')
            general.input['riskecg'] = prediccionEcg
            general.input['sincope'] = sincope
            general.input['ausenciapulso'] = aupulso
            general.input['reanimacion'] = reanimacion
            general.input['arritmia'] = av
            general.input['historiamsc'] = historiamsc
            general.input['historiaenf'] = histenfmsc
            general.input['diagenf'] = enfmsc
            general.input['actifisica'] = ejercicio
            general.input['eventosobresalto'] = sobresalto
            general.input['mgenetica'] = mutacion
            general.input['historialpmsc'] = historiamsc
            general.compute()
            diagnostico = general.output['diagnostico']
            data = {
                'edad': edad, 'riskecg': prediccionEcg, 'fc': fc, 'qtc': qtc, 'brugada': brugada, 'av': av,
                'sincope': sincope, 'aupulso': aupulso, 'ejercicio': ejercicio, 'sobresalto': sobresalto,
                'mutacion': mutacion, 'historiamsc': historiamsc, 'reanimacion': reanimacion,
                'histofammsc': histofammsc, 'histenfmsc': histenfmsc, 'enfms': enfmsc, 'arritmia': arritmia,
                'diagnostico': diagnostico
            }
            response = JsonResponse(data, status=status.HTTP_200_OK)
            return response
            # enviamos respuesta

def validar_datos(request):
        campos = [
            'edad', 'fc', 'qtc', 'pbrugada', 'avofv', 'sincope', 'aupulso',
            'ejercicio', 'sobresalto', 'mutacion', 'historiamsc', 'reanimacion',
            'histofammsc', 'histenfmsc', 'enfmsc'
        ]

        errores = []

        for campo in campos:
            valor = request.data.get(campo)
            print(valor)
            print(type(valor))
            if(isinstance(valor, bool)):
               valor = int(valor == 'True')
            if not str(valor).isdigit():
                errores.append(f"{campo.capitalize()} solo puede contener caracteres numéricos.")
            elif int(valor) < 0:
                errores.append(f"{campo.capitalize()} no puede ser un número negativo.")
        return errores

class PacientHListView(generics.ListAPIView):
    serializer_class = PacienSerializer

    def get_queryset(self):
        # Filtrar pacientes masculinos y que tengan al menos un electrocardiograma con valores no nulos en qtc_dii y fc
        return Pacientes.objects.filter(
            sexo='H'
        ).distinct()

class PacientMListView(generics.ListAPIView):
    serializer_class = PacienSerializer

    def get_queryset(self):
        # Filtrar pacientes femeninas y que tengan al menos un electrocardiograma con valores no nulos en qtc_dii y fc
        return Pacientes.objects.filter(
            sexo='M'
        ).distinct()

class HolterPorExpediente(ModelViewSet):
    serializer_class = HolterSerializer
    queryset = Holter.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Holter.objects.filter(idexpedientes=id_expediente)

class ProcedimientosPorExpediente(ModelViewSet):
    serializer_class = ProcedSerializer
    queryset = Procedimientos.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Procedimientos.objects.filter(idexpediente=id_expediente)

class MedicamentosPorExpediente(ModelViewSet):
    serializer_class = MedicamentosSerializer
    queryset = Medicamentos.objects.all()

    def get_queryset(self):
        id_expediente = self.kwargs.get('expediente_id')  # Obtener el ID del usuario de los argumentos de la URL
        return Medicamentos.objects.filter(expediente_id=id_expediente)

class ImgElectroById(ModelViewSet):
    serializer_class = ImagenElectrocardiogramaSerializer
    queryset = ImagenElectrocardiograma.objects.all()

    def get_queryset(self):
        id_img = self.kwargs.get('img_id')
        return ImagenElectrocardiograma.objects.filter(electrocardiograma_id=id_img)
