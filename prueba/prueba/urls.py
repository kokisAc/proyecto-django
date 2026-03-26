from django.contrib import admin
from django.urls import path
from inicio import views
from django.conf import settings
from registros import views as views_registros

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views_registros.registros, name="Principal"),
    path('contacto/', views_registros.contacto, name="Contacto"),
    path('nombre/', views.nombre, name="Nombre"),
    path('formulario/', views.formulario, name="Formulario"),
    path('ejemplo/', views.ejemplo, name="Ejemplo"),
    path('registrar/', views_registros.registrar, name="Registrar"),
    path('consultar/', views_registros.consulta, name="Consulta"),
    path('eliminarComentario/<int:id>/', views_registros.eliminarComentarioContacto, name="Eliminar"),
    path('editarComentario/<int:id>/', views_registros.editarComentarioContacto, name="Editar"),
    path('comentario/<int:id>/', views_registros.consultarComentarioIndividual, name="ConsultaIndividual"),
    path('subir', views_registros.archivos, name="Subir"),
    path('consultasSQL', views_registros.consultasSQL, name="Sql"),
    path('seguridad', views.seguridad, name="Seguridad"),
]

if settings.DEBUG:
    from django.conf.urls.static import static 
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
