from django.shortcuts import render

def index(request):
    return render(request, "home.html", {"mensagem": "Teste server Django - postgres criado"})