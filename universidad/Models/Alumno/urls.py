from django.urls import path
from . import views

app_name = 'alumno'
urlpatterns = [
    path('',                     views.alumno_list,   name='list'),
    path('crear/',               views.alumno_create, name='create'),
    path('<int:pk>/',            views.alumno_detail, name='detail'),
    path('<int:pk>/editar/',     views.alumno_edit,   name='edit'),
    path('<int:pk>/eliminar/',   views.alumno_delete, name='delete'),

#para el crud de catedraticos
    # ===== CRUD CATEDRATICO =====
    path("catedraticos/", views.catedratico_list, name="catedratico_list"),
    path("catedraticos/crear/", views.catedratico_create, name="catedratico_create"),
    path("catedraticos/<int:pk>/", views.catedratico_detail, name="catedratico_detail"),
    path("catedraticos/<int:pk>/editar/", views.catedratico_edit, name="catedratico_edit"),
    path("catedraticos/<int:pk>/eliminar/", views.catedratico_delete, name="catedratico_delete"),

    path('cursos/',        views.cursos_list,        name='cursos_list'),
    path('asignaciones/',  views.asignaciones_list,  name='asignaciones_list'),
    path('inscripciones/', views.inscripciones_list, name='inscripciones_list'),
    path('notas/',         views.notas_list,         name='notas_list'),
]


