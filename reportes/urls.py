from django.urls import path
from . import views

app_name = 'reportes'

urlpatterns = [
    path('', views.index, name='index'),
    path('sesion/<int:pk>/pdf/', views.sesion_pdf, name='sesion_pdf'),
    path('evolucion/<int:pk>/pdf/', views.evolucion_pdf, name='evolucion_pdf'),
    path('historia/<int:pk>/pdf/', views.historia_clinica_pdf, name='historia_pdf'),
    path('plan/<int:plan_id>/pdf/', views.plan_pdf, name='plan_pdf'),
]