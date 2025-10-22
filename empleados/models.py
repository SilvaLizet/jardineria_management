from django.db import models

class Empleado(models.Model):
    id_emp = models.AutoField(primary_key=True)
    nom_emp = models.CharField(max_length=100, verbose_name="Nombre")
    ap_emp = models.CharField(max_length=100, verbose_name="Apellido")
    puesto_emp = models.CharField(max_length=100, verbose_name="Puesto")
    tel_emp = models.CharField(max_length=15, verbose_name="Teléfono")
    fecha_contrat_emp = models.DateField(verbose_name="Fecha de Contratación")

    def __str__(self):
        return f"{self.nom_emp} {self.ap_emp} - {self.puesto_emp}"