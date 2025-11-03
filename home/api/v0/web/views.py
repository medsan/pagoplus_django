from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from home.api.v0.web.serializers import UserRegisterSerializer

@api_view(["POST"])
@permission_classes([AllowAny])
@csrf_exempt
def register(request):
    serializer = UserRegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"detail": "Conta criada com sucesso!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
@permission_classes([AllowAny])
@csrf_exempt
def login_view(request):
    username_or_email = request.data.get("username")
    password = request.data.get("password")
    
    print(f"DEBUG: Tentativa de login com: '{username_or_email}'")
    print(f"DEBUG: Request headers: {request.headers}")

    # Primeiro, verifica se é um email válido
    if "@" in username_or_email:
        # É um email, tenta encontrar o usuário por email
        try:
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username
            print(f"DEBUG: Email '{username_or_email}' encontrado, username: '{username}'")
        except User.DoesNotExist:
            print(f"DEBUG: Email '{username_or_email}' não encontrado")
            return Response({"detail": "Email não encontrado"}, status=status.HTTP_401_UNAUTHORIZED)
    else:
        # É um username
        username = username_or_email
        print(f"DEBUG: Usando como username: '{username}'")

    user = authenticate(username=username, password=password)
    print(f"DEBUG: Resultado da autenticação: {user}")
    
    if user is not None:
        login(request, user)
        print(f"DEBUG: Login realizado com sucesso para usuário: {user.username}")
        return Response({"detail": "Login bem-sucedido"}, status=status.HTTP_200_OK)
    else:
        print(f"DEBUG: Falha na autenticação para username: '{username}'")
        return Response({"detail": "Credenciais inválidas"}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(["POST"])
@csrf_exempt
def logout_view(request):
    logout(request)
    return Response({"detail": "Logout realizado com sucesso"}, status=status.HTTP_200_OK)
