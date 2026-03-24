from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Alumno
from .forms import AlumnoForm

def alumno_list(request):
    query   = request.GET.get('q', '')
    alumnos = Alumno.objects.all()

    if query:
        alumnos = alumnos.filter(first_name__icontains=query) \
                | alumnos.filter(last_name__icontains=query)  \
                | alumnos.filter(email__icontains=query)

    return render(request, 'alumno/list.html', {
        'alumnos': alumnos,
        'query':   query
    })

def alumno_detail(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    return render(request, 'alumno/detail.html', {'alumno': alumno})

def alumno_create(request):
    form = AlumnoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Alumno registrado correctamente.')
        return redirect('alumno:list')
    return render(request, 'alumno/form.html', {
        'form':  form,
        'title': 'Nuevo Alumno'
    })

def alumno_edit(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    form   = AlumnoForm(request.POST or None, instance=alumno)
    if form.is_valid():
        form.save()
        messages.success(request, 'Alumno actualizado correctamente.')
        return redirect('alumno:list')
    return render(request, 'alumno/form.html', {
        'form':  form,
        'title': f'Editar: {alumno.first_name} {alumno.last_name}'
    })

def alumno_delete(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        alumno.delete()
        messages.success(request, 'Alumno eliminado.')
        return redirect('alumno:list')
    return render(request, 'alumno/confirm_delete.html', {'alumno': alumno})



# --- mis demas views ---

# ===== CRUD CATEDRATICO =====

from .models import Catedratico
from .forms import CatedraticoForm

def catedratico_list(request, catedratico=None):
    catedraticos = Catedratico.objects.all()
    return render(request, "catedratico/list.html", {"catedraticos": catedraticos})

def catedratico_detail(request, pk):
    catedratico = get_object_or_404(Catedratico, pk=pk)
    return render(request, "catedratico/detail.html", {"catedratico": catedratico})

def catedratico_create(request):
    form = CatedraticoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Catedrático creado correctamente.")
        return redirect("alumno:catedratico_list")
    return render(request, "catedratico/form.html", {"form": form, "title": "Nuevo Catedrático"})

def catedratico_edit(request, pk):
    catedratico = get_object_or_404(Catedratico, pk=pk)
    form = CatedraticoForm(request.POST or None, instance=catedratico)
    if form.is_valid():
        form.save()
        messages.success(request, "Catedrático actualizado correctamente.")
        return redirect("alumno:catedratico_list")
    return render(request, "catedratico/form.html", {
        "form": form,
        "title": f"Editar: {catedratico.nombres} {catedratico.apellidos}"
    })

def catedratico_delete(request, pk):
    catedratico = get_object_or_404(Catedratico, pk=pk)
    if request.method == "POST":
        catedratico.delete()
        messages.success(request, "Catedrático eliminado.")
        return redirect("alumno:catedratico_list")
    return render(request, "catedratico/confirm_delete.html", {"catedratico": catedratico})
    return render(request, "catedratico/confirm_delete.html", {"catedratico": catedratico})

# curso

from .models import Curso
from .forms import CursoForm

def curso_list(request):
    cursos = Curso.objects.all()
    return render(request, "curso/list.html", {"cursos": cursos})

def curso_detail(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    return render(request, "curso/detail.html", {"curso": curso})

def curso_create(request):
    form = CursoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Curso creado correctamente.")
        return redirect("alumno:curso_list")
    return render(request, "curso/form.html", {"form": form, "title": "Nuevo Curso"})

def curso_edit(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    form = CursoForm(request.POST or None, instance=curso)
    if form.is_valid():
        form.save()
        messages.success(request, "Curso actualizado correctamente.")
        return redirect("alumno:curso_list")
    return render(request, "curso/form.html", {"form": form, "title": f"Editar Curso: {curso.codigo}"})

def curso_delete(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == "POST":
        curso.delete()
        messages.success(request, "Curso eliminado.")
        return redirect("alumno:curso_list")
    return render(request, "curso/confirm_delete.html", {"curso": curso})

def asignaciones_list(request):
    return render(request, "alumno/asignaciones.html")

def inscripciones_list(request):
    return render(request, "alumno/inscripciones.html")

def notas_list(request):
    return render(request, "alumno/notas.html")