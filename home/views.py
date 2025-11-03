from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
import requests

def home(request):
    if not request.user.is_authenticated:
        return redirect('login_page')
    return render(request, "home.html", {"mensagem": "Página inicial (testando API)"})

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        api_url = "http://localhost:8000/api/v0/web/login/"
        response = requests.post(api_url, json={
            "username": username,
            "password": password
        })

        if response.status_code == 200:
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Usuário ou senha incorretos."})

    return render(request, "login.html")

def register_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        api_url = "http://localhost:8000/api/v0/web/register/"
        try:
            response = requests.post(api_url, json={
                "username": username,
                "email": email,
                "password": password
            })

            if response.status_code == 201:
                data = response.json()
                user = authenticate(request, username=username, password=password)
                if user:
                    login(request, user)
                return redirect("home")
            else:
                # Tratar diferentes tipos de erro da API
                try:
                    data = response.json()
                    if isinstance(data, dict):
                        # Se tem erros específicos por campo
                        if 'username' in data:
                            error_msg = f"Erro no username: {data['username'][0] if isinstance(data['username'], list) else data['username']}"
                        elif 'email' in data:
                            error_msg = f"Erro no email: {data['email'][0] if isinstance(data['email'], list) else data['email']}"
                        elif 'password' in data:
                            error_msg = f"Erro na senha: {data['password'][0] if isinstance(data['password'], list) else data['password']}"
                        elif 'detail' in data:
                            error_msg = data['detail']
                        else:
                            # Mostrar todos os erros se não conseguir identificar um específico
                            error_parts = []
                            for field, errors in data.items():
                                if isinstance(errors, list):
                                    error_parts.append(f"{field}: {errors[0]}")
                                else:
                                    error_parts.append(f"{field}: {errors}")
                            error_msg = "; ".join(error_parts) if error_parts else "Erro de validação desconhecido"
                    else:
                        error_msg = f"Erro da API: {data}"
                except ValueError:
                    # Se não conseguir fazer parse do JSON
                    error_msg = f"Erro HTTP {response.status_code}: {response.text[:200]}"
                
                return render(request, "register.html", {"error": error_msg})
                
        except requests.exceptions.RequestException as e:
            error_msg = f"Erro de conexão com a API: {str(e)}"
            return render(request, "register.html", {"error": error_msg})

    return render(request, "register.html")


def logout_view(request):
    logout(request)
    return redirect('login_page')
