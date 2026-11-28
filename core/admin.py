from django.contrib import admin
from .models import Servico, Barbeiro, Agendamento


@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'duracao_minutos')


@admin.register(Barbeiro)
class BarbeiroAdmin(admin.ModelAdmin):
    list_display = ('nome', 'especialidade')


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'servico', 'barbeiro', 'data', 'horario', 'status')
    list_filter = ('status', 'data', 'barbeiro')
