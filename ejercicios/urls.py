from django.urls import path
from . import views

app_name = 'ejercicios'

urlpatterns = [
    path('', views.lista_ejercicios, name='lista'),
    path('<int:pk>/', views.detalle_ejercicio, name='detalle'),
    path('nuevo/', views.crear_ejercicio, name='crear'),
    path('<int:pk>/editar/', views.editar_ejercicio, name='editar'),
    path('plan/<int:paciente_id>/', views.plan_paciente, name='plan_paciente'),
    path('plan/<int:paciente_id>/crear/', views.crear_plan, name='crear_plan'),
    path('plan/agregar/<int:plan_id>/', views.agregar_ejercicios_plan, name='agregar_ejercicios_plan'),
    path('plan/eliminar/<int:pk>/', views.eliminar_ejercicio_plan, name='eliminar_ejercicio_plan'),
    path('plan/imprimir/<int:plan_id>/', views.imprimir_plan, name='imprimir_plan'),
]