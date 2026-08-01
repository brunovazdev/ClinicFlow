from django.db import models

# Create your models here.

class Especialidade(models.Model):
    nome = models.CharField(max_length=200)

    def __str__(self):
        return self.nome

class Medico(models.Model):
    nome = models.CharField(max_length=200)
    especialidade = models.ForeignKey(Especialidade, on_delete=models.CASCADE)
    crm = models.CharField(max_length=6)

    def __str__(self):
        return self.nome

class Paciente(models.Model):
    nome = models.CharField(max_length=200)
    cpf = models.CharField(max_length=11)
    telefone = models.CharField(max_length=11)
    data_nascimento = models.DateField()

    def __str__(self):
        return self.nome

class Agendamento(models.Model):
    datadecriacao =  models.DateTimeField(auto_now_add=True)
    hora_agendamento = models.DateTimeField(null=True)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.paciente} com Médico: {self.medico}'

'''
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
'''