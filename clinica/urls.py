from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('criarespecialidade/', views.criar_especialidade, name='criar_especialidade'),
    path('criarpaciente/', views.criar_paciente, name='criar_paciente'),
    path('criarmedico/', views.criar_medico, name='criar_medico'),
    path('criaragendamento/', views.criar_agendamento, name='criar_agendamento'),
    path('editarespecialidade/<int:especialidade_id>/', views.editar_especialidade, name='editar_especialidade'),
    path('excluirespecialiadade/<int:especialidade_id>/', views.excluir_especialidade, name='excluir_especialidade'),
    path('editarpaciente/<int:paciente_id>/', views.editar_paciente, name='editar_paciente'),
    path('excluirpaciente/<int:paciente_id>/', views.excluir_paciente, name='excluir_paciente'),
    path('editarmedico/<int:medico_id>/', views.editar_medico, name='editar_medico'),
    path('excluirmedico/<int:medico_id>/', views.excluir_medico, name='excluir_medico'),
    path('editaragendamento/<int:agendamento_id>/', views.editar_agendamento, name='editar_agendamento'),
    path('excluiragendamento/<int:agendamento_id>/', views.excluir_agendamento, name='excluir_agendamento'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='clinica/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

]