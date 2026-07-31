from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
import io
from sesiones.models import Sesion, Evolucion
from pacientes.models import Paciente
from ejercicios.models import PlanEjercicios, EjercicioPlan

@login_required
def sesion_pdf(request, pk):
    sesion = get_object_or_404(Sesion, pk=pk)
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph("Sesión Kinésica", styles['Title']))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(f"<b>Paciente:</b> {sesion.paciente.nombre_completo()}", styles['Normal']))
    story.append(Paragraph(f"<b>Fecha:</b> {sesion.fecha.strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    story.append(Paragraph(f"<b>Tipo:</b> {sesion.get_tipo_tratamiento_display()}", styles['Normal']))
    story.append(Paragraph(f"<b>Dolor:</b> {sesion.dolor_pre_sesion}→{sesion.dolor_post_sesion}/10 | ROM: {sesion.rango_movimiento}° | Fuerza: {sesion.fuerza_muscular}/5", styles['Normal']))
    if sesion.observaciones:
        story.append(Paragraph(f"<b>Observaciones:</b> {sesion.observaciones.replace(chr(10), '<br/>')}", styles['Normal']))
    doc.build(story)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="sesion_{sesion.paciente.apellido}.pdf"'
    return response

@login_required
def evolucion_pdf(request, pk):
    evolucion = get_object_or_404(Evolucion, pk=pk)
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph("Evolución Kinésica", styles['Title']))
    story.append(Paragraph(f"<b>Paciente:</b> {evolucion.paciente.nombre_completo()} | <b>Fecha:</b> {evolucion.fecha.strftime('%d/%m/%Y')}", styles['Normal']))
    story.append(Paragraph(f"ROM: {evolucion.rango_movimiento}° | Fuerza: {evolucion.fuerza_muscular}/5 | Dolor: {evolucion.dolor_promedio}/10", styles['Normal']))
    if evolucion.logros:
        story.append(Paragraph(f"<b>Logros:</b> {evolucion.logros.replace(chr(10), '<br/>')}", styles['Normal']))
    doc.build(story)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="evolucion_{evolucion.paciente.apellido}.pdf"'
    return response

@login_required
def historia_clinica_pdf(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    sesiones = Sesion.objects.filter(paciente=paciente).order_by('-fecha')[:10]
    evoluciones = Evolucion.objects.filter(paciente=paciente).order_by('-fecha')[:5]
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph(f"Historia Clínica - {paciente.nombre_completo()}", styles['Title']))
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(f"DNI: {paciente.dni} | Edad: {paciente.edad()} años | Tel: {paciente.telefono}", styles['Normal']))
    story.append(Paragraph(f"Obra Social: {paciente.get_obra_social_display()} | Ingreso: {paciente.fecha_ingreso.strftime('%d/%m/%Y')}", styles['Normal']))
    story.append(Paragraph(f"Zona: {paciente.zona_afectada} | Diagnóstico: {paciente.diagnostico_medico}", styles['Normal']))
    story.append(Spacer(1, 0.5*cm))
    if sesiones:
        story.append(Paragraph("<b>Últimas Sesiones:</b>", styles['Heading2']))
        for s in sesiones[:5]:
            story.append(Paragraph(f"{s.fecha.strftime('%d/%m/%Y')} - Dolor: {s.dolor_pre_sesion}→{s.dolor_post_sesion} | ROM: {s.rango_movimiento}°", styles['Normal']))
    if evoluciones:
        story.append(Paragraph("<b>Evoluciones:</b>", styles['Heading2']))
        for e in evoluciones[:5]:
            story.append(Paragraph(f"{e.fecha.strftime('%d/%m/%Y')} | ROM: {e.rango_movimiento}° | Fuerza: {e.fuerza_muscular}/5 | Dolor: {e.dolor_promedio}/10", styles['Normal']))
    doc.build(story)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="historia_{paciente.apellido}.pdf"'
    return response

@login_required
def plan_pdf(request, plan_id):
    plan = get_object_or_404(PlanEjercicios, pk=plan_id)
    ejercicios = EjercicioPlan.objects.filter(plan=plan).order_by('orden')
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm, topMargin=1.5*cm, bottomMargin=1.5*cm)
    color_primary = HexColor('#667eea')
    color_dark = HexColor('#2d3748')
    color_gray = HexColor('#718096')
    color_light_bg = HexColor('#f7fafc')
    styles = getSampleStyleSheet()
    body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=8, textColor=color_dark, spaceAfter=3, fontName='Helvetica', leading=11)
    small_style = ParagraphStyle('Small', parent=styles['Normal'], fontSize=7, textColor=color_gray, fontName='Helvetica', leading=9)
    story = []
    story.append(HRFlowable(width="100%", thickness=3, color=color_primary, spaceAfter=8))
    story.append(Paragraph("PLAN DE EJERCICIOS", ParagraphStyle('Title', parent=styles['Title'], fontSize=16, textColor=color_dark, spaceAfter=2, alignment=TA_CENTER, fontName='Helvetica-Bold')))
    story.append(Paragraph(f"<b>Paciente:</b> {plan.paciente.nombre_completo()} | <b>Fecha:</b> {plan.fecha_asignacion.strftime('%d/%m/%Y')} | <b>Zona:</b> {plan.paciente.zona_afectada}", body_style))
    story.append(Spacer(1, 0.3*cm))
    if plan.observaciones:
        story.append(Paragraph(f"<b>Observaciones:</b> {plan.observaciones}", body_style))
    story.append(Spacer(1, 0.3*cm))
    for ep in ejercicios:
        story.append(Paragraph(f"<b>{ep.orden}. {ep.ejercicio.nombre}</b> — {ep.series}x{ep.repeticiones} · {ep.descanso_segundos}s descanso", body_style))
        story.append(Paragraph(ep.ejercicio.descripcion, small_style))
        story.append(Spacer(1, 0.15*cm))
    doc.build(story)
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="plan_{plan.paciente.apellido}.pdf"'
    return response

@login_required
def index(request):
    return render(request, 'reportes/index.html')