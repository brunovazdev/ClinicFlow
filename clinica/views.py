from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *

# Create your views here.

@login_required
def home(request):
    contexto = {
        'agendamentos': Agendamento.objects.order_by('hora_agendamento'),
        'especialidades': Especialidade.objects.all(),
        'pacientes': Paciente.objects.all(),
        'medicos': Medico.objects.all(),
    }
    return render(request, 'clinica/home.html', contexto)

@login_required
def criar_especialidade(request):
    if request.method == 'POST':
        form = EspecialidadeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EspecialidadeForm()
    return render(request, 'clinica/criar_especialidade.html', {'form': form})

@login_required
def criar_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home') 
    else:
        form = PacienteForm() #devolve o form em branco
    return render(request, 'clinica/criar_paciente.html', {'form': form})

@login_required
def criar_medico(request):
    if request.method == 'POST':
        form = MedicoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MedicoForm()
    return render(request, 'clinica/criar_medico.html', {'form': form})

@login_required
def criar_agendamento(request):
    if request.method == 'POST':
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AgendamentoForm()
    return render(request, 'clinica/criar_agendamento.html', {'form': form})

@login_required
def editar_especialidade(request, especialidade_id):
    especialidade = get_object_or_404(Especialidade, id=especialidade_id)
    if request.method == 'POST': 
        form = EspecialidadeForm(request.POST, instance=especialidade) #instance pro cod ja vir com os atributos do produto
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EspecialidadeForm(instance=especialidade)
    return render(request, 'clinica/criar_especialidade.html', {'form': form})

@login_required
def excluir_especialidade(request, especialidade_id):
    especialidade = get_object_or_404(Especialidade, id=especialidade_id)
    if request.method == 'POST':
        especialidade.delete()
        return redirect('home')
    return render(request, 'clinica/excluir_especialidade.html', {'especialidade': especialidade})

@login_required
def editar_medico(request, medico_id):
    medico = get_object_or_404(Medico, id=medico_id)
    if request.method == 'POST': 
        form = MedicoForm(request.POST, instance=medico) #instance pro cod ja vir com os atributos do produto
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MedicoForm(instance=medico)
    return render(request, 'clinica/criar_medico.html', {'form': form})

@login_required
def excluir_medico(request, medico_id):
    medico = get_object_or_404(Medico, id=medico_id)
    if request.method == 'POST':
        medico.delete()
        return redirect('home')
    return render(request, 'clinica/excluir_medico.html', {'medico': medico})

@login_required
def editar_paciente(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)
    if request.method == 'POST': 
        form = PacienteForm(request.POST, instance=paciente) #instance pro cod ja vir com os atributos do produto
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PacienteForm(instance=paciente)
    return render(request, 'clinica/criar_paciente.html', {'form': form})

@login_required
def excluir_paciente(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)
    if request.method == 'POST':
        paciente.delete()
        return redirect('home')
    return render(request, 'clinica/excluir_paciente.html', {'paciente': paciente})

@login_required
def editar_agendamento(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id)
    if request.method == 'POST':
        form = AgendamentoForm(request.POST, instance=agendamento)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AgendamentoForm(instance=agendamento)
    return render(request, 'clinica/criar_agendamento.html', {'agendamento': agendamento})

@login_required
def excluir_agendamento(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id)
    if request.method == 'POST':
        agendamento.delete()
        return redirect('home')
    return render(request, 'clinica/excluir_agendamento.html', {'agendamento': agendamento})