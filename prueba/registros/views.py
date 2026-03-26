from django.shortcuts import render
from .models import Alumnos
from .models import ComentarioContacto
from .forms import ComentarioContactoForm
from django.shortcuts import get_object_or_404
from django.shortcuts import render, get_object_or_404, redirect
from .models import Archivos
from .forms import FormArchivos
from django.contrib import messages

#Accedemos al modelo de alumnos que contiene la estructura de la tabla

# Create your views here.
def registros(request):
       alumnos=Alumnos.objects.all()
       #all recupera todos los objetos del modelo (registro de la tabla alumno)
       return render(request,"registros/principal.html",{'8A':alumnos})
    #Indicamos el lugar donde se renderiza el resultado de esta vista
    #y enviamos la lista de alumnos recuperados

def registrar(request):
       if request.method == 'POST':
              form = ComentarioContactoForm(request.POST)
              if form.is_valid(): #Si los datos recibidos son correctos
                     form.save()#inserta
                     consultas=ComentarioContacto.objects.all()
                     return render(request,'registros/contacto.html',
                                   {'consulta':consultas})
       form = ComentarioContactoForm()
       #Si algo sale mal se reenvian al formulario los datos ingresados
       return render(request,'registros/contacto.html',{'form':form})

def contacto(request):
       return render(request,"registros/contacto.html")
      #indicamos el lugar donde se renderizara el resultado de esta vista


def consulta(request):
       consultas=ComentarioContacto.objects.all()
       return render(request,"registros/comentarios.html",{'consulta':consultas})

def eliminarComentarioContacto(request,id,
                               confirmacion='registros/confirmarEliminacion.html'):
       comentario = get_object_or_404(ComentarioContacto, id=id)
       if request.method=='POST':
              comentario.delete()
              comentarios=ComentarioContacto.objects.all()
              return render(request,"registros/comentarios.html",
                            {'consulta':comentarios})
       return render(request, confirmacion, {'object': comentario})

def consultarComentarioIndividual(request, id):
       comentario=ComentarioContacto.objects.get(id=id)
       #get permite establecer una condicionante a ka consulta y recupera los objetos 
       #del modelo que cumple la condicion (registro de la tabla comentariosContacto)
       #get se emplea cuando se sabe que solo hay un objeto que coincide con su consulta
       return render(request, "registros/formEditarComentario.html",
              {'comentario': comentario})
       #Indicamos el lugar donde se renderizará el resultado de esta vista
       #y enviamos la lista de comentarios recuperados


def editarComentarioContacto(request, id):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST, instance=comentario)
        if form.is_valid():
            form.save()
            return redirect('Consulta')  # redirige a la lista de consultas
    else:
        form = ComentarioContactoForm(instance=comentario)
    return render(request, 'registros/formEditarComentario.html', {'form': form, 'comentario': comentario})


def archivos(request):
    if request.method == 'POST':
        form = FormArchivos(request.POST, request.FILES)
        if form.is_valid():
            titulo = request.POST['titulo']
            descripcion = request.POST['descripcion']
            archivo = request.FILES['archivo']
            insert = Archivos(titulo=titulo, descripcion=descripcion, archivo=archivo)
            insert.save()
            return render(request,"registros/archivos.html") 
        else:
         messages.error(request, "Error al procesar el formulario")
    else:
     return render(request, "registros/archivos.html", {'archivo':Archivos})


def consultasSQL(request):
       alumnos=Alumnos.objects.raw('SELECT id, matricula, nombre, carrera, turno, imagen FROM registros_alumnos WHERE carrera="TI" ORDER BY turno DESC')
       return render(request,"registros/consultas.html", {'8A':alumnos})
