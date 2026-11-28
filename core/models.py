from django.db import models
from django.contrib.auth.models import User


class Servico(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Serviço")
    preco = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Preço (R$)")
    duracao_minutos = models.IntegerField(default=30, verbose_name="Duração (min)")

    class Meta:
        verbose_name = "Serviço"
        verbose_name_plural = "Serviços"

    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"


class Barbeiro(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Barbeiro")
    especialidade = models.CharField(max_length=100, verbose_name="Especialidade")

    class Meta:
        verbose_name = "Barbeiro"
        verbose_name_plural = "Barbeiros"

    def __str__(self):
        return f"{self.nome} ({self.especialidade})"


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('CONFIRMADO', 'Confirmado'),
        ('CANCELADO', 'Cancelado'),
    ]

    cliente = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Cliente")
    barbeiro = models.ForeignKey(Barbeiro, on_delete=models.CASCADE, verbose_name="Barbeiro")
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE, verbose_name="Serviço")
    data = models.DateField(verbose_name="Data do Corte")
    horario = models.TimeField(verbose_name="Horário")
    observacao = models.TextField(blank=True, null=True, verbose_name="Observações")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='CONFIRMADO')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Agendamento"
        verbose_name_plural = "Agendamentos"
        ordering = ['data', 'horario']

    def __str__(self):
        return f"{self.cliente.username} - {self.servico.nome} ({self.data} às {self.horario})"
