from django.urls import path
from . import views

urlpatterns = [
    path('',views.home),
    path('registrarEmpleado/', views.registrarEmpleado),
    path('editarEmpleado/<rut>', views.editarEmpleado),
    path('formularioeditarEmpleado/', views.formularioeditarEmpleado),
    path('borrarEmpleado/<rut>', views.borrarEmpleado)
]