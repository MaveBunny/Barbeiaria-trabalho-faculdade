# 💈 Sistema de Barbearia - Navalha de Ouro (Projeto Django ADS 3º Período)

Projeto acadêmico desenvolvido em **Python + Django**, utilizando o padrão arquitetural **MVT (Model-View-Template)**, banco de dados relacional **SQLite** e estilização com **Bootstrap 5**.

## 🎯 Objetivo do Projeto
Conectar um fluxo completo de **Autenticação (Login e Cadastro de Clientes)** a uma **Página Principal de Barbearia**, onde o cliente autenticado pode:
1. Fazer login (ou criar uma conta nova);
2. Ser redirecionado automaticamente para a página interna da Barbearia (`@login_required`);
3. Visualizar a tabela de preços dos serviços e os barbeiros disponíveis;
4. Agendar um corte escolhendo serviço, barbeiro, data e horário;
5. Consultar e cancelar seus próprios agendamentos.

---

## 🗂️ Estrutura do Projeto (Padrão 3º Período ADS)

```text
barbearia_ads/
├── barbearia_project/       # Configurações globais do projeto Django
│   ├── settings.py          # Configuração de apps, banco SQLite e LOGIN_URL
│   ├── urls.py              # Roteamento principal
│   └── wsgi.py
├── core/                    # App principal da Barbearia
│   ├── migrations/          # Migrações do banco de dados
│   ├── templates/core/      # Templates HTML com herança (base.html)
│   │   ├── base.html        # Layout base com Bootstrap 5 e tema escuro/dourado
│   │   ├── login.html       # Página de Login
│   │   ├── cadastro.html    # Página de Cadastro de Cliente
│   │   └── barbearia.html   # Página principal da Barbearia (pós-login)
│   ├── admin.py             # Registro das tabelas no Django Admin
│   ├── models.py            # Classes Servico, Barbeiro e Agendamento (ORM)
│   ├── urls.py              # Rotas do app (login, cadastro, barbearia, logout)
│   └── views.py             # Lógica de autenticação e CRUD de agendamentos
├── manage.py
└── requirements.txt
```

---

## 🚀 Como Executar o Projeto no seu Computador

1. **Abra o terminal na pasta do projeto:**
   ```bash
   cd barbearia_ads
   ```

2. **(Opcional) Crie e ative um ambiente virtual (`venv`):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Instale o Django:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Crie as tabelas no banco de dados SQLite:**
   ```bash
   python manage.py migrate
   ```

5. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```

6. **Acesse no navegador:**
   - **Tela de Login:** `http://127.0.0.1:8000/`
   - **Tela da Barbearia (após login):** `http://127.0.0.1:8000/barbearia/`
   - **Painel Administrativo Django:** `http://127.0.0.1:8000/admin/`
