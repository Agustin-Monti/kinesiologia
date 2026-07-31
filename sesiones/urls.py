from django.urls import path
from . import views

app_name = 'sesiones'

urlpatterns = [
    path('paciente/<int:paciente_id>/', views.lista_sesiones, name='lista'),
    path('paciente/<int:paciente_id>/nueva/', views.crear_sesion, name='crear'),
    path('<int:pk>/', views.detalle_sesion, name='detalle'),
    path('evolucion/nueva/<int:paciente_id>/', views.crear_evolucion, name='evolucion'),
    path('evolucion/ver/<int:pk>/', views.detalle_evolucion, name='detalle_evolucion'),
]