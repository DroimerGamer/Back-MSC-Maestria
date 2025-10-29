from drf_yasg.openapi import Response
from rest_framework.response import Response as resp
from rest_framework import viewsets, status
from rest_framework.exceptions import NotFound
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from pacientes.models import Pacientes
from pacientes.api.serializers import PacientesSerializer
from pacientes.models import Origen
from pacientes.api.serializers import OrigenSerializer
from rest_framework.decorators import action

class PacientesApiViewSet(ModelViewSet):
    serializer_class = PacientesSerializer
    queryset = Pacientes.objects.all()

class TotalPacientesView(APIView):
    def get(self, request, *args, **kwargs):
        total_pacientes = Pacientes.objects.count()
        return resp({'total': total_pacientes}, status=status.HTTP_200_OK)
class OrigenApiViewSet(ModelViewSet):
    serializer_class = OrigenSerializer
    queryset = Origen.objects.all()

class TotalNinosView(APIView):
    def get(self, request, *args, **kwargs):
        num_ninos = Pacientes.objects.filter(sexo='H').count()
        num_ninas = Pacientes.objects.filter(sexo='M').count()
        return resp({'ninos': num_ninos, 'ninas': num_ninas}, status=status.HTTP_200_OK)

class PacientePorDoctorViewSet(viewsets.ModelViewSet):
    queryset = Pacientes.objects.all()
    serializer_class = PacientesSerializer

    def get_queryset(self):
        usuario_id = self.kwargs.get('pk')  # Obtener el ID del usuario de los argumentos de la URL
        return Pacientes.objects.filter(usuario_id=usuario_id)

