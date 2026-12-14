from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Consulta


def gerenciar_consultas(request):
    if request.method == 'POST':
        paciente = request.POST.get('paciente')
        medico = request.POST.get('medico')
        especialidade = request.POST.get('especialidade')
        data = request.POST.get('data')
        horario = request.POST.get('horario')

        conflito = Consulta.objects.filter(
            medico=medico, data=data, horario=horario
        ).exists()

        if conflito:
            messages.error(request, 'Falha: Este médico já possui consulta nesse dia e horário.')
        else:
            Consulta.objects.create(
                paciente=paciente,
                medico=medico,
                especialidade=especialidade,
                data=data,
                horario=horario
            )
            messages.success(request, 'Sucesso: Consulta agendada com êxito.')
            return redirect('gerenciar_consultas')

    consultas = Consulta.objects.all().order_by('data', 'horario')
    return render(request, 'agendamentos/index.html', {'consultas': consultas})
