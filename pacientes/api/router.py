from rest_framework.routers import DefaultRouter, SimpleRouter
from pacientes.api.views import PacientesApiViewSet, OrigenApiViewSet, PacientePorDoctorViewSet

router_pacientes = DefaultRouter()
router_pacientes.register(prefix='pacientes',basename='pacientes', viewset=PacientesApiViewSet)

router_origen = DefaultRouter()
router_origen.register(prefix='origen', basename='origen', viewset=OrigenApiViewSet)

router_pacientes_por_doctor = DefaultRouter()
router_pacientes_por_doctor.register(r'pacientes_por_doctor', viewset=PacientePorDoctorViewSet, basename='pacientes_por_doctor')