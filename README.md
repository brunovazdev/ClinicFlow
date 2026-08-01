# ClinicFlow

Sistema interno de gestão para clínicas, desenvolvido em Django. Permite que recepcionistas e médicos cadastrem especialidades, profissionais, pacientes e agendamentos, com autenticação protegendo todo o sistema.

> Projeto de estudo, construído como sequência prática após um [sistema de HelpDesk em Flask](#), aplicando os conceitos fundamentais do Django: ORM, relacionamentos entre modelos, autenticação, forms e admin.

## Funcionalidades

- **CRUD completo** para Especialidades, Médicos, Pacientes e Agendamentos
- **Relacionamentos entre modelos**: um médico pertence a uma especialidade; um agendamento vincula um médico e um paciente
- **Autenticação obrigatória**: todas as páginas exigem login (sistema de uso interno, sem acesso do paciente)
- **Painel administrativo** customizado (listagem, filtros e busca) para gestão rápida dos dados
- **Listagem de agendamentos** ordenada pela consulta mais próxima

## Stack

- **Backend:** Python 3.14 + Django 6.0.7
- **Banco de dados:** SQLite (ambiente de desenvolvimento)
- **Frontend:** HTML + CSS puro, templates Django com herança (`base.html`)

## Modelagem

```
Especialidade ─┐
               ├─▶ Medico ─┐
                           ├─▶ Agendamento
               Paciente ───┘
```

- `Especialidade`: nome
- `Medico`: nome, CRM, especialidade (FK)
- `Paciente`: nome, CPF, telefone, data de nascimento
- `Agendamento`: médico (FK), paciente (FK), data/hora da consulta, data de criação (automática)

## Como rodar localmente

```bash
# clonar o repositório
git clone https://github.com/brunovazdev/ClinicFlow.git
cd ClinicFlow

# criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# instalar dependências
pip install django

# aplicar as migrations
python manage.py migrate

# criar um usuário para acessar o sistema
python manage.py createsuperuser

# rodar o servidor
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/` e faça login com o usuário criado.

## Autor

Desenvolvido por [Bruno Vaz](https://github.com/brunovazdev) como parte dos estudos em desenvolvimento back-end com Python.