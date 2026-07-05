from django.db import models

class Funcionario(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=11, unique=True)
    cargo = models.CharField(max_length=50)
    
    # NOVOS CAMPOS: Onde este funcionário deve bater o ponto?
    latitude_trabalho = models.FloatField(default=-23.550520)  # Ex: Coordenada padrão da empresa
    longitude_trabalho = models.FloatField(default=-46.633308)
    raio_permitido_metros = models.IntegerField(default=100)    # Distância máxima que ele pode estar do local

    def __str__(self):
        return self.nome