from django.contrib import admin
from .models import Empleado

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('nom_emp', 'ap_emp', 'puesto_emp', 'tel_emp', 'fecha_contrat_emp')
    list_filter = ('puesto_emp', 'fecha_contrat_emp')
    search_fields = ('nom_emp', 'ap_emp', 'puesto_emp')
    ordering = ('ap_emp', 'nom_emp')