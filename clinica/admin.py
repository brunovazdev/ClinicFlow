from django.contrib import admin
from .models import *


class EspecialidadeAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)


class MedicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'crm', 'especialidade')
    list_filter = ('especialidade',)
    search_fields = ('nome', 'crm')


class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'telefone', 'data_nascimento')
    search_fields = ('nome', 'cpf')


class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'medico', 'hora_agendamento')
    list_filter = ('medico', 'hora_agendamento')
    ordering = ('hora_agendamento',)


admin.site.register(Especialidade, EspecialidadeAdmin)
admin.site.register(Medico, MedicoAdmin)
admin.site.register(Paciente, PacienteAdmin)
admin.site.register(Agendamento, AgendamentoAdmin)