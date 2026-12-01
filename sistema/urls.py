from django.contrib import admin
from django.urls import path
from institucion import views

urlpatterns = [
    path('admin/', admin.site.urls),

    #Logica del login
    path('', views.mostrarLogin),
    path('ayuda', views.mostrarAyuda),
    path('login', views.iniciarSesion),
    path('logout', views.cerrarSesion),
    path('actualizar_pass', views.ActualizarContrasena),

    #Paginas a mostrar para administrador
    path('menu_administrador', views.mostrarMenuAdministrador),
    path('gestion_funcionarios', views.mostrarFormRegistrarFuncionario),
    path('gestion_matriculas', views.mostrarFormRegistrarMatricula),
    path('gestion_cursos', views.mostrarFormRegistrarCurso),
    path('historial_adm', views.mostrarHistorialAdministrador),
    path('perfil_adm', views.mostrarPerfilAdministrador),

    #Acciones del administrador
    path('registrar_admin', views.registrarUsuarioAdministrador),
    path('registrar_docente', views.registrarUsuarioDocente),
    path('borrar_usuario/<int:id>', views.BorrarUsuario),
    path('registrar_curso', views.registrarCurso),
    path('consultar_funcionario', views.consultar_funcionario, name='consultar_funcionario'),
    path('actualizar_funcionario/<int:id>', views.Editar_funcionario),
    path('borrar_curso/<int:id>', views.BorrarCurso),
    path('registrar_apoderado', views.RegistrarApoderado),
    path('registrar_alumno', views.RegistrarAlumno),
    path('editar_curso/<int:id>', views.MostrarEditarCurso),
    path('actualizar_curso/<int:id>', views.EditarCurso),
    path('informacion_alumno/<int:id>', views.MostrarDatosMatricula),
    path('borrar_alumno/<int:id>', views.CancelarMatricula),

    #Paginas a mostrar para docente
    path('menu_docente', views.mostrarMenuDocente),
    path('perfil_doc', views.mostrarPerfilDocente),
    path('ver_jefatura', views.mostrarVerJefatura),
    path('ver_cursos', views.mostrarVerCursos),

    #Acciones del docente
    path('ver_seleccion/<int:id>', views.MostrarDatosCurso),

]
