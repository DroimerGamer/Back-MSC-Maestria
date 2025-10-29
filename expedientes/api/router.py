from rest_framework.routers import DefaultRouter
from expedientes.api.views import *

router_expediente = DefaultRouter()
router_expediente.register(prefix='expedientes', basename='expedientes', viewset=ExpedienteApiViewSet)

router_expediente_user = DefaultRouter()
router_expediente_user.register(prefix='expedientes_user', basename='expedientes_user', viewset=ExpedienteApiViewSet)

router_hospital = DefaultRouter()
router_hospital.register(prefix='hospitales', basename='hospitales', viewset=HospitalApiViewSet)

router_electro = DefaultRouter()
router_electro.register(prefix='electro', basename='electro', viewset=ElectroApiViewSet)

router_img_electro = DefaultRouter()
router_img_electro.register(prefix='imgelectro', basename='imgelectro', viewset=ImagenElectroApiViewSet)

router_eco = DefaultRouter()
router_eco.register(prefix='eco', basename='eco', viewset=EcoApiViewSet)

router_holter = DefaultRouter()
router_holter.register(prefix='holter', basename='holter', viewset=HolterApiViewSet)

router_proced = DefaultRouter()
router_proced.register(prefix='procedimientos', basename='procedimientos', viewset=ProcedApiViewSet)

router_sintomas = DefaultRouter()
router_sintomas.register(prefix='sintomas', basename='sintomas', viewset=SintomasApiViewSet)

router_diagnostico = DefaultRouter()
router_diagnostico.register(prefix='diagnostico', basename='diagnostico', viewset=DiagnostivoApiViewSet)

router_prueb_esf = DefaultRouter()
router_prueb_esf.register(prefix='prueb_esf', basename='prueb_esf', viewset=PruebaEsfuerzoApiViewSet)

router_estef = DefaultRouter()
router_estef.register(prefix='estef', basename='estef', viewset=EstEfApiViewSet)

router_prediccion = DefaultRouter()
router_prediccion.register(prefix='prediccion',basename='prediccion', viewset=PrediccionApiViewSet)

router_predicciones = DefaultRouter()
router_predicciones.register(prefix='predicciones',basename='predicciones', viewset=PrediccionesApiViewSet)

router_pred = DefaultRouter()
router_pred.register(prefix='pred', basename='pred', viewset=PredApiViewSet)

router_medic = DefaultRouter()
router_medic.register(prefix='medic', basename='medic', viewset=MedicamentosApiViewSet)
