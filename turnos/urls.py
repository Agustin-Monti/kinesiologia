from django.urls import path
from . import views

app_name = 'turnos'

urlpatterns = [
    path('agenda/', views.agenda, name='agenda'),
    path('lista/', views.lista_turnos, name='lista'),
    path('nuevo/', views.crear_turno, name='crear'),
    path('<int:pk>/estado/', views.cambiar_estado_turno, name='cambiar_estado'),
]