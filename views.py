from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Empleado
from datetime import datetime

def index(request):
    empleados = Empleado.objects.all().order_by('ap_emp', 'nom_emp')
    return render(request, 'empleados/index.html', {'empleados': empleados})

def agregar_empleado(request):
    if request.method == 'POST':
        try:
            # Crear empleado manualmente
            fecha_str = request.POST.get('fecha_contrat_emp')
            fecha_formateada = datetime.strptime(fecha_str, '%Y-%m-%d').date()
            
            Empleado.objects.create(
                nom_emp=request.POST.get('nom_emp'),
                ap_emp=request.POST.get('ap_emp'),
                puesto_emp=request.POST.get('puesto_emp'),
                tel_emp=request.POST.get('tel_emp'),
                fecha_contrat_emp=fecha_formateada
            )
            return redirect('index')
        except Exception as e:
            return render(request, 'empleados/agregar_empleado.html', {'error': str(e)})
    
    return render(request, 'empleados/agregar_empleado.html')

def editar_empleado(request, id_emp):
    empleado = get_object_or_404(Empleado, pk=id_emp)
    if request.method == 'POST':
        try:
            # Actualizar empleado manualmente
            fecha_str = request.POST.get('fecha_contrat_emp')
            fecha_formateada = datetime.strptime(fecha_str, '%Y-%m-%d').date()
            
            empleado.nom_emp = request.POST.get('nom_emp')
            empleado.ap_emp = request.POST.get('ap_emp')
            empleado.puesto_emp = request.POST.get('puesto_emp')
            empleado.tel_emp = request.POST.get('tel_emp')
            empleado.fecha_contrat_emp = fecha_formateada
            empleado.save()
            return redirect('index')
        except Exception as e:
            return render(request, 'empleados/editar_empleado.html', {'empleado': empleado, 'error': str(e)})
    
    return render(request, 'empleados/editar_empleado.html', {'empleado': empleado})

def eliminar_empleado(request, id_emp):
    empleado = get_object_or_404(Empleado, pk=id_emp)
    if request.method == 'POST':
        empleado.delete()
        return redirect('index')
    return render(request, 'empleados/eliminar_empleado.html', {'empleado': empleado})