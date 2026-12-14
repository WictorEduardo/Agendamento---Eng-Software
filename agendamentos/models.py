from django.db import models


class Consulta(models.Model):
    paciente = models.CharField(max_length=100)
    medico = models.CharField(max_length=100)
    especialidade = models.CharField(max_length=80)
    data = models.DateField()
    horario = models.TimeField()

    def __str__(self):
        return f"{self.paciente} - {self.medico} ({self.data} às {self.horario})"
