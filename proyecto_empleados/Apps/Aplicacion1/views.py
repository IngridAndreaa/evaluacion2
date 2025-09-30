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

def borrarEmpleado(request, rut):
    #Crear una variable que recupere el empleado que desea eliminar
    vempleado = Empleado.objects.get(rut=rut) # pylint: disable=no-member #obtener(get)el rut del empleado a partir del parametro rut
    vempleado.delete() #Borrar empleado
    #proceder  a redireccionar  hacia la ruta raiz de la aplicacion que se debe importar previamente para que funcione
    return redirect('/')

def editarEmpleado(request, rut):
     #Crear una variable que recupere el empleado que desea editar
    vempleado = Empleado.objects.get(rut=rut) # pylint: disable=no-member #obtener(get)el rut del empleado a partir del parametro rut
    #retornar un render a una plantilla y enviar el rut del empleado para visualizar los datos que seran editados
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

