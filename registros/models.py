from django.db import models
from funcionarios.models import Funcionario

class RegistroPonto(models.Model):
    # Liga o ponto ao funcionário cadastrado
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    
    # Grava a hora automática em que o ponto foi recebido
    data_hora = models.DateTimeField(auto_now_add=True)
    
    # Coordenadas do GPS do celular
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.funcionario.nome} - {self.data_hora}"