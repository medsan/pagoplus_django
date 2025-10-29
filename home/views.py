from django.shortcuts import render

def index(request):
    return render(request, "home.html", {"mensagem": "Teste 2 server Django - João Paulo"})