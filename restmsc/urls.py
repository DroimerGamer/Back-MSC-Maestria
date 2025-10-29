
from django.contrib import admin
from django.urls import path, include
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from pacientes.api.router import router_pacientes, router_origen, router_pacientes_por_doctor
from expedientes.api.router import  *
from expedientes.api.views import PrediccionApiViewSet
from pacientes.api.views import PacientePorDoctorViewSet, TotalPacientesView, TotalNinosView
from django.conf import settings
from django.conf.urls.static import static

schema_view = get_schema_view(
   openapi.Info(
      title="Proyecto MSC",
      default_version='v1',
      description="Documentación de proyecto predicción de  MSC",
      terms_of_service="https://www.google.com/policies/terms/",
      contact=openapi.Contact(email="oscar.velez891@gmail.com"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   # permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redocs/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('api/',include('users.api.router')),
    path('api/', include(router_pacientes.urls)),
    path('api/',include(router_origen.urls)),
    path('api/', include(router_hospital.urls)),
    path('api/', include(router_expediente.urls)),
    path('api/', include(router_electro.urls)),
   # path('api/', include(router_eco.urls)),
    path('api/', include(router_holter.urls)),
    path('api/', include(router_proced.urls)),
    path('api/', include(router_sintomas.urls)),
    path('api/', include(router_diagnostico.urls)),
    #path('api/', include(router_prueb_esf.urls)),
    path('api/', include(router_estef.urls)),
    path('api/', include(router_predicciones.urls)),
    path('api/', include(router_medic.urls)),
    path('api/', include(router_img_electro.urls)),
    path('api/prediccion', PrediccionApiViewSet.as_view()),
    path('api/predic', PredApiViewSet.as_view()),
    path('api/pacientes_por_doctor/<int:pk>/', PacientePorDoctorViewSet.as_view({'get': 'list'}), name='pacientes_por_doctor_list'),
    path('api/expediente_user/<int:pk>/', ExpedienteApiViewSet.as_view({'get': 'list'}), name='expediente_user'),
    path('api/pred/<int:expediente_id>/', PrediccionesPorExpediente.as_view({'get': 'list'}), name='predicciones-por-expediente'),
    path('api/pred/count/', PrediccionmscCountView.as_view(), name='prediccionmsc-count'),
    path('api/tholter/count/', HolterCountView.as_view(), name='holter-count'),
    path('api/electrocardiograma/<int:expediente_id>/', ElectroPorExpediente.as_view({'get': 'list'}), name='electro-por-expediente'),
    path('api/diagnostico/exp/<int:expediente_id>/', DiagnosticoPorExpediente.as_view({'get': 'list'}), name='diagnostico-por-expediente'),
    path('api/sintomas/exp/<int:expediente_id>/', SintomasPorExpediente.as_view({'get': 'list'}), name='sintomas-por-expediente'),
    path('api/electrocardiograma/count/', ElectrocardiogramaCountView.as_view(), name='electrocardiograma-count'),
    path('api/total-pacientes/', TotalPacientesView.as_view(), name='total-pacientes'),
    path('api/total-ninos/', TotalNinosView.as_view(), name='total-ninos'),
    path('api/pacientes-detalles/', PacientesDetallesAPIView.as_view(), name='pacientes-detalles'),
    path('api/pacientsh/', PacientHListView.as_view(), name='pacienteh-list'),
    path('api/pacientsm/', PacientMListView.as_view(), name='pacienteh-list'),
    path('api/holterbyexp/<int:expediente_id>/', HolterPorExpediente.as_view({'get': 'list'}),  name='holter-por-expediente'),
    path('api/procbyexp/<int:expediente_id>/', ProcedimientosPorExpediente.as_view({'get': 'list'}), name='procedemientos-por-expediente'),
    path('api/medicbyexp/<int:expediente_id>/', MedicamentosPorExpediente.as_view({'get': 'list'}), name='medicamentos-por-expediente'),
    path('api/imgbyid/<int:img_id>', ImgElectroById.as_view({'get': 'list'}), name='img-electro-by-id'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
