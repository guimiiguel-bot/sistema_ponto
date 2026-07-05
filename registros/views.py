import math

def calcular_distancia(lat1, lon1, lat2, lon2):
    # Raio da Terra em metros
    R = 6371000 
    
    # Converte graus para radianos
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    # Fórmula de Haversine
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    distancia = R * c
    return distancia  # Retorna o resultado em metros
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import RegistroPontoSerializer
from funcionarios.models import Funcionario  # Certifique-se de que este import existe

@api_view(['POST'])
def bater_ponto(request):
    serializer = RegistroPontoSerializer(data=request.data)
    
    if serializer.is_valid():
        # 1. Pega os dados que o celular acabou de enviar
        id_funcionario = request.data.get('funcionario')
        lat_celular = float(request.data.get('latitude'))
        lon_celular = float(request.data.get('longitude'))
        
        # 2. Busca no banco de dados as regras daquele funcionário específico
        try:
            funcionario_cadastrado = Funcionario.objects.get(id=id_funcionario)
        except Funcionario.DoesNotExist:
            return Response({"erro": "Funcionário não encontrado."}, status=status.HTTP_404_NOT_FOUND)
        
        # 3. Calcula a distância entre o celular e o local correto de trabalho
        distancia_calculada = calcular_distancia(
            lat_celular, lon_celular,
            funcionario_cadastrado.latitude_trabalho,
            funcionario_cadastrado.longitude_trabalho
        )
        
        # 4. A TRAVA: Se a distância for maior que o raio permitido, bloqueia!
        if distancia_calculada > funcionario_cadastrado.raio_permitido_metros:
            return Response({
                "erro": "Ponto recusado. Você está fora do limite da empresa.",
                "distancia_atual_metros": round(distancia_calculada, 2),
                "limite_permitido_metros": funcionario_cadastrado.raio_permitido_metros
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 5. Se passou na trava, salva normalmente com sucesso!
        serializer.save()
        return Response({"mensagem": "Ponto registrado com sucesso!"}, status=status.HTTP_201_CREATED)
        
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from django.shortcuts import render

# Esta função apenas entrega a tela do aplicativo para o celular
def tela_aplicativo(request):
    return render(request, 'app.html')