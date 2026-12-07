from django.shortcuts import render

from .models import *

from django.shortcuts import render, redirect, get_object_or_404

from .models import Categoria

from .forms import CategoriaForm

from .forms import *

def detalhes_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)
    return render(request, 'categoria/detalhes.html', {'categoria': categoria})

def remover_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)
    categoria.delete()
    return redirect('categoria')

def index(request):
    return render(request,'index.html')

def categoria(request):
    contexto = {
        'lista': Categoria.objects.all().order_by('-id'),
    }
    return render(request, 'categoria/lista.html',contexto)

def editar_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categoria/formulario.html', {'form': form})

def detalhes_categoria(request, id):
    categoria = Categoria.objects.get(pk=id)
    return render(request, 'categoria/detalhes.html', {'categoria': categoria})

def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)  # instancia o modelo com os dados do form
        if form.is_valid():  # faz a validação do formulário
            form.save()  # salva a instancia do modelo no banco de dados
            return redirect('categoria')  # redireciona para a listagem
    else:  # método é get, novo registro
        form = CategoriaForm()  # formulário vazio
    contexto = {
        'form': form,
    }
    return render(request, 'categoria/formulario.html', contexto)