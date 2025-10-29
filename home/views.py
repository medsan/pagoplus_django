from django.shortcuts import render

def index(request):
    return render(request, "home.html", {"mensagem": "Teste 3 server Django - João Paulo"})