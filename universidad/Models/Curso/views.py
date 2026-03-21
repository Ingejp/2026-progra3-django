from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Curso
from .forms import CursoForm


def curso_list(request):
    query  = request.GET.get('q', '')
    cursos = Curso.objects.all()

    if query:
        cursos = cursos.filter(nombre__icontains=query) \
               | cursos.filter(codigo__icontains=query)

    return render(request, 'curso/list.html', {
        'cursos': cursos,
        'query':  query
    })


def curso_detail(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    return render(request, 'curso/detail.html', {'curso': curso})


def curso_create(request):
    form = CursoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Curso creado correctamente.')
        return redirect('curso:list')
    return render(request, 'curso/form.html', {
        'form':  form,
        'title': 'Nuevo Curso'
    })


def curso_edit(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    form  = CursoForm(request.POST or None, instance=curso)
    if form.is_valid():
        form.save()
        messages.success(request, 'Curso actualizado correctamente.')
        return redirect('curso:list')
    return render(request, 'curso/form.html', {
        'form':  form,
        'title': f'Editar: {curso.nombre}'
    })


def curso_delete(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso eliminado.')
        return redirect('curso:list')
    return render(request, 'curso/confirm_delete.html', {'curso': curso})
