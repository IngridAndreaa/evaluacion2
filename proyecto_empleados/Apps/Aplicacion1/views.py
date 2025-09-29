from django.shortcuts import render, redirect
from .models import Empleado # Importa el modelo - tabla de empleados

# Create your views here.

def home(request):
    EmpleadosListado = Empleado.objects.all() # pylint: disable=no-member #retornar todos los registros del modelo
    return render(request, 'gestionEmpleados.html', {'empleados':EmpleadosListado}) # se crea una variable Empleados
 
def registrarEmpleado(request):
    vrut=request.POST['txtrut']
    vnombre=request.POST['txtnombre']
    vapellido=request.POST['txtapellido']
    vcargo=request.POST['txtcargo']
    vedad=request.POST['txtedad']

    vempleado = Empleado.objects.create(rut=vrut,nombre=vnombre,apellido=vapellido,cargo=vcargo,edad=vedad) # pylint: disable=no-member
    return redirect('/')

def editarEmpleado(request, rut):
    vempleado = Empleado.objects.get(rut=rut) # pylint: disable=no-member
    return render(request, "editarempleado.html", {"empleado":vempleado})

def formularioeditarEmpleado(request):
    vrut=request.POST['txtrut']
    vnombre=request.POST['txtnombre']
    vapellido=request.POST['txtapellido']
    vcargo=request.POST['txtcargo']
    vedad=request.POST['txtedad']

    vempleado = Empleado.objects.get(rut=vrut)  # pylint: disable=no-member
    vempleado.nombre = vnombre
    vempleado.apellido = vapellido
    vempleado.cargo = vcargo
    vempleado.edad = vedad
    vempleado.save()
    return redirect('/')

def borrarEmpleado(request, rut):
    vempleado = Empleado.objects.get(rut=rut) # pylint: disable=no-member
    vempleado.delete()
    return redirect('/')
