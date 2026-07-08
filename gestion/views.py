from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Cliente

@login_required
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'gestion/lista_clientes.html', {'clientes': clientes})