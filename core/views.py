from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Servico, Barbeiro, Agendamento


def login_view(request):
    """Tela de Login que redireciona para a página da barbearia após autenticar."""
    if request.user.is_authenticated:
        return redirect('home_barbearia')

    if request.method == 'POST':
        usuario = request.POST.get('username')
        senha = request.POST.get('password')

        user = authenticate(request, username=usuario, password=senha)
        if user is not None:
            login(request, user)
            messages.success(request, f'Bem-vindo de volta, {user.first_name or user.username}!')
            return redirect('home_barbearia')
        else:
            messages.error(request, 'Usuário ou senha inválidos. Tente novamente.')

    return render(request, 'core/login.html')


def cadastro_view(request):
    """Tela de cadastro rápido de novos clientes."""
    if request.user.is_authenticated:
        return redirect('home_barbearia')

    if request.method == 'POST':
        nome = request.POST.get('first_name')
        usuario = request.POST.get('username')
        email = request.POST.get('email')
        senha = request.POST.get('password')
        confirmar_senha = request.POST.get('confirm_password')

        if senha != confirmar_senha:
            messages.error(request, 'As senhas não coincidem!')
            return render(request, 'core/cadastro.html')

        if User.objects.filter(username=usuario).exists():
            messages.error(request, 'Este nome de usuário já está em uso.')
            return render(request, 'core/cadastro.html')

        novo_usuario = User.objects.create_user(
            username=usuario,
            email=email,
            password=senha,
            first_name=nome
        )
        login(request, novo_usuario)
        messages.success(request, 'Conta criada com sucesso! Bem-vindo à Barbearia Navalha de Ouro.')
        return redirect('home_barbearia')

    return render(request, 'core/cadastro.html')


def logout_view(request):
    """Encerra a sessão do usuário e volta para a página de login."""
    logout(request)
    messages.info(request, 'Você saiu da sua conta.')
    return redirect('login')


def popular_dados_iniciais():
    """Cria serviços e barbeiros padrão na primeira vez que o sistema roda."""
    if Servico.objects.count() == 0:
        Servico.objects.create(nome="Corte Degradê / Americano", preco=45.00, duracao_minutos=40)
        Servico.objects.create(nome="Corte Social na Tesoura", preco=40.00, duracao_minutos=30)
        Servico.objects.create(nome="Barba Terapia com Toalha Quente", preco=35.00, duracao_minutos=30)
        Servico.objects.create(nome="Combo Completo (Cabelo + Barba + Sobrancelha)", preco=70.00, duracao_minutos=60)
        Servico.objects.create(nome="Pezinho e Acabamento", preco=20.00, duracao_minutos=15)

    if Barbeiro.objects.count() == 0:
        Barbeiro.objects.create(nome="Lucas 'Navalha'", especialidade="Especialista em Degradê e Freestyle")
        Barbeiro.objects.create(nome="Matheus Silva", especialidade="Barba Clássica e Corte na Tesoura")
        Barbeiro.objects.create(nome="Rafael Costa", especialidade="Visagismo e Combo Completo")


@login_required
def home_barbearia(request):
    """Página principal da Barbearia (acessível apenas após o login)."""
    popular_dados_iniciais()

    if request.method == 'POST':
        servico_id = request.POST.get('servico')
        barbeiro_id = request.POST.get('barbeiro')
        data = request.POST.get('data')
        horario = request.POST.get('horario')
        observacao = request.POST.get('observacao', '')

        if servico_id and barbeiro_id and data and horario:
            servico = get_object_or_404(Servico, id=servico_id)
            barbeiro = get_object_or_404(Barbeiro, id=barbeiro_id)

            Agendamento.objects.create(
                cliente=request.user,
                servico=servico,
                barbeiro=barbeiro,
                data=data,
                horario=horario,
                observacao=observacao,
                status='CONFIRMADO'
            )
            messages.success(request, f'Agendamento confirmado para {data} às {horario} com {barbeiro.nome}!')
            return redirect('home_barbearia')
        else:
            messages.error(request, 'Por favor, preencha todos os campos obrigatórios do agendamento.')

    servicos = Servico.objects.all()
    barbeiros = Barbeiro.objects.all()
    meus_agendamentos = Agendamento.objects.filter(cliente=request.user).exclude(status='CANCELADO')

    context = {
        'servicos': servicos,
        'barbeiros': barbeiros,
        'agendamentos': meus_agendamentos,
    }
    return render(request, 'core/barbearia.html', context)


@login_required
def cancelar_agendamento(request, agendamento_id):
    """Permite ao cliente cancelar um horário agendado."""
    agendamento = get_object_or_404(Agendamento, id=agendamento_id, cliente=request.user)
    agendamento.status = 'CANCELADO'
    agendamento.save()
    messages.warning(request, 'Seu agendamento foi cancelado.')
    return redirect('home_barbearia')
