from rest_framework import serializers
from .models import RegistroPonto

class RegistroPontoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroPonto
        # São os dados que vamos exigir que o celular envie
        fields = ['funcionario', 'latitude', 'longitude']
        # Nota: 'data_hora' não está aqui porque o seu servidor vai preencher sozinho no momento que a requisição chegar!