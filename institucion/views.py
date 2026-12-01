from django.shortcuts import render
from institucion.models import Funcionario, Historial, Apoderado, Alumno, Curso
from datetime import datetime
from django.shortcuts import get_object_or_404
import random
import string

# Perfil ADMIN creado por defecto: no se lista ni se puede modificar o eliminar.
# Ajuste este valor al rut_funcionario con el que lo creó.
RUT_ADMIN_DEFECTO = 'ADMIN'

def esAdministrador(request):
    return request.session.get('estadoLogin') is True and request.session.get('tipoUsuario') == "ADMIN"

def listarFuncionarios():
    return Funcionario.objects.exclude(rut_funcionario=RUT_ADMIN_DEFECTO).values()

def passAleatoria(tamano):
    caracteres = string.ascii_letters + string.digits
    password = ''.join(random.choice(caracteres)
    for x in range(tamano))
    return password

def mostrarLogin(request):
    return render(request,'login.html')

def mostrarAyuda(request):
    return render(request,'ayuda.html')

def iniciarSesion(request):
    if request.method == "POST":
        rut = request.POST.get('rut')
        pas = request.POST.get('password')

        if not rut or not pas:
            return render(request, 'login.html', {'r2': 'Debe ingresar RUT y contraseña.'})

        if 'contador' not in request.session:
            request.session['contador'] = 0

        funcionario = Funcionario.objects.filter(rut_funcionario=rut).first()

        if not funcionario:
            request.session['contador'] += 1
            return render(request, 'login.html', {'r2': 'El RUT no está registrado.'})

        if funcionario.estado == "BLOQUEADO":
            return render(request, 'login.html', {'r2': 'Su cuenta está bloqueada, contacte al administrador.'})

        if funcionario.password != pas:
            request.session['contador'] += 1

            if request.session['contador'] >= 3:
                funcionario.estado = "BLOQUEADO"
                funcionario.save()
                return render(request, 'login.html', {'r2': 'Cuenta bloqueada por intentos fallidos.'})

            return render(request, 'login.html', {'r2': 'Contraseña incorrecta.'})

        if funcionario.estado == "INACTIVO":
            request.session['rutUsuario'] = rut
            return render(request, 'contrasena.html', {'rutUsuario': rut})

        request.session['contador'] = 0
        request.session['estadoLogin'] = True
        request.session['idUsuario'] = funcionario.id
        request.session['rutUsuario'] = rut
        request.session['tipoUsuario'] = funcionario.tipo

        Historial.objects.create(
            rut_funcionario=funcionario,
            descripcion_historial='Inicio de sesión',
            tabla_afectada='',
            fecha_hora=datetime.now()
        )

        if funcionario.tipo == "ADMIN":
            return render(request, 'index-adm.html')
        else:
            return render(request, 'index-doc.html')

    return render(request, 'login.html', {'r2': 'Ingreso de sesión inválido'})

    
def ActualizarContrasena(request):
    if request.method == "POST":
        # Obtener el RUT desde la sesión
        rut = request.session.get('rutUsuario')

        if not rut:
            return render(request, 'login.html', {'r2': 'La sesión expiró. Inicie sesión nuevamente.'})

        # Obtener las contraseñas ingresadas
        nueva_contrasena = request.POST.get('txtpass')
        confirmar_contrasena = request.POST.get('txtpassrep')

        # Validar que las contraseñas coincidan
        if nueva_contrasena != confirmar_contrasena:
            return render(request, 'contrasena.html', {'r2': 'Las contraseñas no coinciden'})

        try:
            # Obtener el funcionario por su RUT
            funcionario = Funcionario.objects.get(rut_funcionario=rut)

            # Actualizar los datos del funcionario
            funcionario.password = nueva_contrasena
            funcionario.estado = "ACTIVO"
            funcionario.save()

            # Registrar la acción en el historial
            Historial.objects.create(
                rut_funcionario=funcionario,
                descripcion_historial='Actualiza la contraseña',
                tabla_afectada='',
                fecha_hora=datetime.now(),
            )

            return render(request, 'login.html', {'r': 'Contraseña actualizada correctamente, vuelva a iniciar sesión.'})
        
        except Funcionario.DoesNotExist:
            return render(request, 'login.html', {'r2': 'El funcionario no existe. Inicie sesión nuevamente.'})
    
    else:
        return render(request, 'contrasena.html', {'r2': 'Ingreso de contraseñas incorrecto'})


def cerrarSesion(request):
    try:
        del request.session['estadoLogin']
        del request.session['idUsuario']
        del request.session['rutUsuario']
        del request.session['tipoUsuario']

        return render(request, 'login.html')
    except:
        return render(request, 'login.html')
    
def mostrarMenuAdministrador(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":
            return render(request, 'index-adm.html')
        else:
            datos = {
                'r2' : 'No tiene los permisos para acceder.'
            }
            return render(request,'login.html',datos)
    else:
        datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
        return render(request,'login.html',datos)
    
def mostrarMenuDocente(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario != "ADMIN":
            return render(request, 'index-doc.html')
        else:
            datos = {
                'r2' : 'No tiene los permisos para acceder.'
            }
            return render(request,'login.html',datos)
    else:
        datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
        return render(request,'login.html',datos)
    
def mostrarFormRegistrarFuncionario(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":
            fun = listarFuncionarios()
            datos = {
                'fun' : fun
            }
            return render(request, 'gestion-funcionario.html', datos)
        else:
            datos = {
                'r2' : 'No tiene los permisos para acceder.'
            }
            return render(request,'login.html',datos)
    else:
        datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
        return render(request,'login.html',datos)
    
def mostrarFormRegistrarMatricula(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":

            alumnos = Alumno.objects.select_related('curso_alumno', 'apoderado').all()

            datos = {
                'alm': alumnos,
                'cur': Curso.objects.all(), 
            }

            return render(request, 'gestion-matriculas.html', datos)
        else:
            datos = {
                'r2': 'No tiene los permisos para acceder.'
            }
            return render(request, 'login.html', datos)
    else:
        datos = {
            'r2': 'Debe iniciar sesión para ingresar a la plataforma.'
        }
        return render(request, 'login.html', datos)
    
def mostrarFormRegistrarCurso(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":
            doc = Funcionario.objects.filter(tipo='DOCENTE', jefatura = 'No').values()

            cur = Curso.objects.all()

            datos = {
                'doc' : doc,
                'cur' : cur
            }
            return render(request, 'gestion-cursos.html', datos)
        else:
            datos = {
                'r2' : 'No tiene los permisos para acceder.'
            }
            return render(request,'login.html',datos)
    else:
        datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
        return render(request,'login.html',datos)
    
def mostrarHistorialAdministrador(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":
            his = Historial.objects.all().order_by('-fecha_hora')
            datos = {
                'his' : his
            }
            return render(request, 'historial_adm.html', datos)
        else:
            datos = {
                'r2' : 'No tiene los permisos para acceder.'
            }
            return render(request,'login.html',datos)
    else:
        datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
        return render(request,'login.html',datos)

def mostrarPerfilAdministrador(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario == "ADMIN":
            id_funcionario = request.session.get('idUsuario')
            funcionario = get_object_or_404(Funcionario, id=id_funcionario)

            datos = {
                'funcionario': funcionario
            }
            return render(request, 'perfil-adm.html', datos)
        else:
            datos = {
                'r2': 'No tiene los permisos para acceder.'
            }
            return render(request, 'login.html', datos)
    else:
        datos = {
            'r2': 'Debe iniciar sesión para ingresar a la plataforma.'
        }
        return render(request, 'login.html', datos)
    
def mostrarPerfilDocente(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario != "ADMIN":
            id_funcionario = request.session.get('idUsuario')
            funcionario = get_object_or_404(Funcionario, id=id_funcionario)

            datos = {
                'funcionario': funcionario
            }
            return render(request, 'perfil-doc.html', datos)
        else:
            datos = {
                'r2': 'No tiene los permisos para acceder.'
            }
            return render(request, 'login.html', datos)
    else:
        datos = {
            'r2': 'Debe iniciar sesión para ingresar a la plataforma.'
        }
        return render(request, 'login.html', datos)

def mostrarVerJefatura(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')
    rut_funcionario = request.session.get('rutUsuario')

    if estadoSesion is True:
        if tipoUsuario != "ADMIN":
            try:
                funcionario = Funcionario.objects.get(rut_funcionario=rut_funcionario, jefatura="Sí")
                curso_jefatura = Curso.objects.get(funcionario=funcionario)
                alumnos = Alumno.objects.filter(curso_alumno=curso_jefatura).select_related('apoderado')

                datos = {
                    'funcionario': funcionario,
                    'curso': curso_jefatura,
                    'alumnos': alumnos,
                }
                return render(request, 'ver-jefatura.html', datos)
            except Funcionario.DoesNotExist:
                datos = {
                    'r2': 'No tiene un curso asignado como jefatura.',
                }
                return render(request, 'ver-jefatura.html', datos)
            except Curso.DoesNotExist:
                datos = {
                    'r2': 'No se encontró un curso asignado a su jefatura.',
                }
                return render(request, 'ver-jefatura.html', datos)
        else:
            datos = {
                'r2': 'No tiene los permisos para acceder.'
            }
            return render(request, 'login.html', datos)
    else:
        datos = {
            'r2': 'Debe iniciar sesión para ingresar a la plataforma.'
        }
        return render(request, 'login.html', datos)

    
def mostrarVerCursos(request):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if estadoSesion is True:
        if tipoUsuario != "ADMIN":
            cursos = Curso.objects.select_related('funcionario').all()

            datos = {
                'cur': cursos 
            }
            return render(request, 'ver-cursos.html', datos)
        else:
            datos = {
                'r2': 'No tiene los permisos para acceder.'
            }
            return render(request, 'login.html', datos)
    else:
        datos = {
            'r2': 'Debe iniciar sesión para ingresar a la plataforma.'
        }
        return render(request, 'login.html', datos)


def registrarUsuarioAdministrador(request):
    if not esAdministrador(request):
        return render(request, 'login.html', {'r2': 'No tiene los permisos para acceder.'})
    if request.method == "POST":
        rut = request.POST['txtrutadm']
        nom = request.POST['txtnomadm']
        ape = request.POST['txtapeadm']
        ema = request.POST['txtemaadm']
        pas = passAleatoria(15)
        est = "INACTIVO"
        tip = "ADMIN"

        comprobarRut = Funcionario.objects.filter(rut_funcionario = rut)

        if comprobarRut:

            datos = {
                'fun' : listarFuncionarios(),
                'r2' : 'El funcionario ya se encuentra registrado.'
            }
            return render(request,'gestion-funcionario.html', datos)
        
        else:
            funcionario = Funcionario(
                rut_funcionario = rut,
                nombre = nom,
                apellido = ape,
                password = pas,
                correo = ema,
                estado = est,
                tipo = tip
            )
            funcionario.save()

            usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])

            descripcion = 'Registra un nuevo funcionario (Administrador)'
            tabla = 'Funcionario'
            fecha_hora = datetime.now()
            his = Historial(
                rut_funcionario = usuario_actual,
                descripcion_historial = descripcion,
                tabla_afectada = tabla,
                fecha_hora = fecha_hora,
            )
            his.save()

            fun = listarFuncionarios()

            datos = {
                'fun' : fun,
                'r2' : f'Funcionario registrado correctamente, para el primer inicio de sesión use la contraseña: {str(pas)}'
            }

            return render(request,'gestion-funcionario.html', datos)

    else:
        return render(request,'gestion-funcionario.html')
    
def BorrarUsuario(request, id):
    if not esAdministrador(request):
        return render(request, 'login.html', {'r2': 'No tiene los permisos para acceder.'})
    try:
        fun = Funcionario.objects.get( id = id )
        rut = fun.rut_funcionario

        if rut == RUT_ADMIN_DEFECTO:
            return render(request, 'gestion-funcionario.html', {
                'fun': listarFuncionarios(),
                'r': 'El perfil ADMIN por defecto no se puede eliminar.'
            })
        if fun.id == request.session.get('idUsuario'):
            return render(request, 'gestion-funcionario.html', {
                'fun': listarFuncionarios(),
                'r': 'No puede eliminar su propia cuenta.'
            })

        fun.delete()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])

        descripcion = 'Borro un funcionario ('+str(rut)+')'
        tabla = 'Funcionario'
        fecha_hora = datetime.now()
        his = Historial(
            rut_funcionario = usuario_actual,
            descripcion_historial = descripcion,
            tabla_afectada = tabla,
            fecha_hora = fecha_hora,
        )
        his.save()

        fun = listarFuncionarios()
        datos = {
            'fun' : fun,
            'r2' : 'El funcionario ('+str(rut)+') se elimino correctamente'
        }
        return render(request, 'gestion-funcionario.html', datos)
    
    except:
        fun = listarFuncionarios()
        datos = {
            'fun' : fun,
            'r2' : 'El funcionario ('+str(id)+') no existe. No se puede eliminar'
        }
        return render(request, 'gestion-funcionario.html', datos)
    
def registrarUsuarioDocente(request):
    if not esAdministrador(request):
        return render(request, 'login.html', {'r2': 'No tiene los permisos para acceder.'})
    if request.method == "POST":
        rut = request.POST['txtrutdoc']
        nom = request.POST['txtnomdoc']
        ape = request.POST['txtapedoc']
        ema = request.POST['txtemadoc']
        area = request.POST['txtareadoc']
        pas = passAleatoria(15)
        est = "INACTIVO"
        tip = "DOCENTE"
        jef = "No"

        comprobarRut = Funcionario.objects.filter(rut_funcionario = rut)

        if comprobarRut:

            datos = {
                'fun' : listarFuncionarios(),
                'r2' : 'El funcionario ya se encuentra registrado.'
            }
            return render(request,'gestion-funcionario.html', datos)
        
        else:
            funcionario = Funcionario(
                rut_funcionario = rut,
                nombre = nom,
                apellido = ape,
                password = pas,
                correo = ema,
                estado = est,
                tipo = tip,
                area = area,
                jefatura = jef
            )
            funcionario.save()

            usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])

            descripcion = 'Registra un nuevo funcionario (Docente)'
            tabla = 'Funcionario'
            fecha_hora = datetime.now()
            his = Historial(
                rut_funcionario = usuario_actual,
                descripcion_historial = descripcion,
                tabla_afectada = tabla,
                fecha_hora = fecha_hora,
            )
            his.save()

            fun = listarFuncionarios()

            datos = {
                'fun': fun,
                'r2': f'Funcionario registrado correctamente, para el primer inicio de sesión use la contraseña: {str(pas)}'
            }
            return render(request,'gestion-funcionario.html', datos)

    else:
        return render(request,'gestion-funcionario.html')

from django.shortcuts import get_object_or_404
from datetime import datetime

def registrarCurso(request):
    if request.method == "POST":
        cur = request.POST['txtcurso']
        jef = request.POST['cbojefe']
        
        comprobarCurso = Curso.objects.filter(curso=cur)
        if comprobarCurso.exists():
            datos = {
                'r2': 'El curso ya se encuentra registrado.'
            }
            return render(request, 'gestion-cursos.html', datos)

        funcionario = get_object_or_404(Funcionario, id=jef)

        curso = Curso(
            curso=cur,
            funcionario=funcionario
        )
        curso.save()

        funcionario.jefatura = "Si"
        funcionario.clase_jefatura = cur
        funcionario.save()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
        descripcion = 'Registra un nuevo curso y asigna jefatura'
        tabla = 'Curso'
        fecha_hora = datetime.now()
        Historial.objects.create(
            rut_funcionario=usuario_actual,
            descripcion_historial=descripcion,
            tabla_afectada=tabla,
            fecha_hora=fecha_hora
        )

        doc = Funcionario.objects.filter(tipo='DOCENTE', jefatura = 'No').values()
        cur = Curso.objects.all()
        datos = {
            'doc' : doc,
            'cur': cur,
            'r': 'Curso registrado correctamente y jefatura asignada'
        }
        return render(request, 'gestion-cursos.html', datos)

    else:
        datos = {
            'r2': 'Error al registrar curso.'
        }
        return render(request, 'gestion-cursos.html', datos)

def consultar_funcionario(request):
    if not esAdministrador(request):
        return render(request, 'login.html', {'r2': 'No tiene los permisos para acceder.'})
    if request.method == "POST":
        rut = request.POST.get('txtconsulta')
        try:
            funcionario = Funcionario.objects.get(rut_funcionario=rut)
            return render(request, 'editar-funcionario.html', {
                'funcionario': funcionario
            })
        except Funcionario.DoesNotExist:
            return render(request, 'gestion-funcionario.html', {
                'r': 'Funcionario no encontrado.'
            })

def Editar_funcionario(request, id):
    if not esAdministrador(request):
        return render(request, 'login.html', {'r2': 'No tiene los permisos para acceder.'})
    if Funcionario.objects.filter(id=id, rut_funcionario=RUT_ADMIN_DEFECTO).exists():
        return render(request, 'gestion-funcionario.html', {
            'fun': listarFuncionarios(),
            'r': 'El perfil ADMIN por defecto no se puede modificar.'
        })

    try:
        nom = request.POST['txtnom']
        ape = request.POST['txtape']
        mail = request.POST['txtmail']
        est = request.POST['txtestado']

        fun = Funcionario.objects.get(
            id = id
        )
        fun.nombre = nom
        fun.apellido = ape
        fun.correo = mail
        fun.estado = est
        fun.save()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
        descripcion = 'Modificacion de usuario'
        tabla = 'Funcionario'
        fecha_hora = datetime.now()
        his = Historial(
            rut_funcionario = usuario_actual,
            descripcion_historial = descripcion,
            tabla_afectada = tabla,
            fecha_hora = fecha_hora,
        )
        his.save()

        fun = listarFuncionarios()
        datos = {
            'fun' : fun,
            'r2' : 'Datos actualizados correctamente'
        }
        return render(request, 'gestion-funcionario.html', datos)


    except:
        fun = listarFuncionarios()

        datos = {
            'fun' : fun,
            'r' : 'Error al modificar datos'
        }

        return render(request, 'gestion-funcionario.html', datos)

def BorrarCurso(request, id):
    try:
        cur = Curso.objects.get(id=id)
        nom = cur.curso
        jef = cur.funcionario  
        cur.delete()

        if jef:
            funcionario = get_object_or_404(Funcionario, id=jef.id)
            funcionario.jefatura = "No"
            funcionario.clase_jefatura = ""
            funcionario.save()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])

        descripcion = 'Borró un curso (' + str(nom) + ')'
        tabla = 'Curso'
        fecha_hora = datetime.now()
        his = Historial(
            rut_funcionario=usuario_actual,
            descripcion_historial=descripcion,
            tabla_afectada=tabla,
            fecha_hora=fecha_hora,
        )
        his.save()

        fun = Funcionario.objects.all().values()
        doc = Funcionario.objects.filter(tipo='DOCENTE', jefatura = 'No').values()
        datos = {
            'doc' : doc,
            'fun': fun,
            'r': 'El curso (' + str(nom) + ') se eliminó correctamente'
        }
        return render(request, 'gestion-cursos.html', datos)

    except Curso.DoesNotExist:
        cur = Curso.objects.all().values()
        datos = {
            'cur': cur,
            'r2': 'El curso (' + str(nom) + ') no existe. No se puede eliminar'
        }
        return render(request, 'gestion-cursos.html', datos)

    except Exception as e:
        cur = Curso.objects.all().values()
        datos = {
            'cur': cur,
            'r2': f'Ocurrió un error inesperado: {str(e)}'
        }
        return render(request, 'gestion-cursos.html', datos)

def RegistrarApoderado(request):
    if request.method == "POST":
        rut = request.POST['txtrut']
        nom = request.POST['txtnom']
        ape = request.POST['txtape']
        ema = request.POST['txtema']
        nac = request.POST['nacionalidad']
        eda = request.POST['txteda']

        comprobarRut = Apoderado.objects.filter(rut_apoderado = rut)

        if comprobarRut:
            datos = {
                'r2' : 'El apoderado ya se encuentra registrado.'
            }
            return render(request,'gestion-matriculas.html', datos)
        
        else:
            apoderado = Apoderado(
                rut_apoderado = rut,
                nombre_apoderado = nom,
                apellido_apoderado = ape,
                correo_apoderado = ema,
                nacionalidad_apoderado = nac,
                edad_apoderado = eda
            )
            apoderado.save()
            apoderado = Apoderado.objects.get(id=apoderado.id)

            usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])

            descripcion = 'Registra un nuevo apoderado'
            tabla = 'Apoderado'
            fecha_hora = datetime.now()
            his = Historial(
                rut_funcionario = usuario_actual,
                descripcion_historial = descripcion,
                tabla_afectada = tabla,
                fecha_hora = fecha_hora,
            )
            his.save()

            cur = Curso.objects.all().values()
            datos = {
                'cur' : cur,
                'r': 'Apoderado registrado correctamente, ahora complete el formulario de alumno.',
                'apoderado': apoderado
            }
            return render(request,'matricula-alumno.html', datos)

    else:
        return render(request,'gestion-matriculas.html')
    
def RegistrarAlumno(request):
    if request.method == "POST":
        rut = request.POST['txtrutalm']
        nom = request.POST['txtnomalm']
        ape = request.POST['txtapealm']
        nac = request.POST['nacionalidad-alm']
        eda = request.POST['txtedaalm']
        prom = float(request.POST['txtpromalm'])
        cur = get_object_or_404(Curso, id=request.POST['curso'])
        id_apoderado = request.POST['id_apoderado']

        if not id_apoderado:
            datos = {
                'r2': 'No se ha seleccionado un apoderado válido.'
            }
            return render(request, 'matricula-alumno.html', datos)

        if nac == "misma":
            apoderado = get_object_or_404(Apoderado, id=id_apoderado)
            nac = apoderado.nacionalidad_apoderado

        if prom < 40:
            datos = {
                'r2': 'Alumno no posee promedio aprobatorio.'
            }
            return render(request, 'matricula-alumno.html', datos)
        elif prom > 70:
            datos = {
                'r2': 'Promedio fuera de rango.'
            }
            return render(request, 'matricula-alumno.html', datos)

        comprobarRut = Alumno.objects.filter(rut_alumno=rut)
        if comprobarRut.exists():
            datos = {
                'r2': 'El alumno ya se encuentra registrado.'
            }
            return render(request, 'matricula-alumno.html', datos)
        else:
            apoderado = get_object_or_404(Apoderado, id=id_apoderado)

            alumno = Alumno(
                rut_alumno=rut,
                nombre_alumno=nom,
                apellido_alumno=ape,
                nacionalidad_alumno=nac,
                edad_alumno=eda,
                promedio_alumno=prom,
                curso_alumno=cur,
                apoderado=apoderado
            )
            alumno.save()

            usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
            descripcion = f'Registra un nuevo alumno para el apoderado ({apoderado.nombre_apoderado} {apoderado.apellido_apoderado})'
            tabla = 'Alumno'
            fecha_hora = datetime.now()
            his = Historial(
                rut_funcionario=usuario_actual,
                descripcion_historial=descripcion,
                tabla_afectada=tabla,
                fecha_hora=fecha_hora,
            )
            his.save()

            alumnos = Alumno.objects.select_related('curso_alumno', 'apoderado').all()

            datos = {
                'alm' : alumnos,
                'r': 'Alumno registrado correctamente.'
            }
            return render(request, 'gestion-matriculas.html', datos)

    else:
        return render(request, 'gestion-matriculas.html')
    
def MostrarEditarCurso(request, id):
    try:
        estadoSesion = request.session.get('estadoLogin')
        tipoUsuario = request.session.get('tipoUsuario')

        if estadoSesion is True:
            if tipoUsuario == "ADMIN":

                encontrado = Curso.objects.get(id=id)
                doc = Funcionario.objects.filter(tipo='DOCENTE', jefatura = 'No').values()

                datos = {
                    'encontrado' : encontrado,
                    'doc' : doc
                }

                return render(request, 'editar-curso.html', datos)
            else:
                datos = {
                    'r2' : 'No tiene los permisos para acceder.'
                }
                return render(request,'login.html',datos)

        else:
            datos = {
                'r2' : 'Debe iniciar sesion para ingresar a la plataforma.'
            }
            return render(request,'login.html',datos)

    except:
        cur = Curso.objects.all().values()
        datos = {
            'cur': cur,
            'r2' : 'El id no existe, no se puede actualizar el curso'
        }

        return render(request, 'gestion-cursos.html',datos)
    
def EditarCurso(request, id):
    try:
        cur = request.POST['txtcurso']
        jef = request.POST['cbojefe']

        curs = Curso.objects.get(id=id)
        nuevo_funcionario = Funcionario.objects.get(id=jef)

        if curs.funcionario:
            funcionario_anterior = curs.funcionario
            funcionario_anterior.jefatura = "No"
            funcionario_anterior.clase_jefatura = ""
            funcionario_anterior.save()

        nuevo_funcionario.jefatura = "Sí"
        nuevo_funcionario.clase_jefatura = cur
        nuevo_funcionario.save()

        curs.curso = cur
        curs.funcionario = nuevo_funcionario
        curs.save()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
        descripcion = 'Modificó el curso ('+str(cur)+')'
        tabla = 'Curso'
        fecha_hora = datetime.now()
        his = Historial(
            rut_funcionario=usuario_actual,
            descripcion_historial=descripcion,
            tabla_afectada=tabla,
            fecha_hora=fecha_hora,
        )
        his.save()

        cursos = Curso.objects.all().values()
        datos = {
            'cur': cursos,
            'r': 'Curso actualizado correctamente'
        }
        return render(request, 'gestion-cursos.html', datos)

    except Curso.DoesNotExist:
        cursos = Curso.objects.all().values()
        datos = {
            'cur': cursos,
            'r2': 'El ID del curso no existe, no se puede actualizar'
        }
        return render(request, 'gestion-cursos.html', datos)

    except Funcionario.DoesNotExist:
        cursos = Curso.objects.all().values()
        datos = {
            'cur': cursos,
            'r2': 'El ID del funcionario no es válido, no se puede asignar'
        }
        return render(request, 'gestion-cursos.html', datos)

    except Exception as e:
        cursos = Curso.objects.all().values()
        datos = {
            'cur': cursos,
            'r2': f'Ocurrió un error inesperado: {str(e)}'
        }
        return render(request, 'gestion-cursos.html', datos)
    
def MostrarDatosMatricula(request, id):
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if not estadoSesion:
        datos ={
            'r2' : "Debes iniciar sesión para acceder."
        }
        return render(request, 'login.html', datos)

    if tipoUsuario != "ADMIN":
        datos = {
            'r2': "No tienes permisos para acceder."
        }
        return render(request, 'login.html', datos)

    try:
        alumno = get_object_or_404(Alumno, id=id)
        apoderado = alumno.apoderado
        curso = alumno.curso_alumno
        datos = {
            'alumno': alumno,
            'apoderado': apoderado,
            'curso': curso,
        }

        return render(request, 'datos-matricula.html', datos)

    except Alumno.DoesNotExist:
        datos = {
            'r2' : "El alumno con el ID proporcionado no existe."
        }
        return render(request, 'gestion-matriculas.html',datos)

    except Exception as e:
        datos = {
            'r2' : f"Ocurrió un error inesperado: {e}"
        }
        return render(request, 'gestion-matriculas.html',datos)

def CancelarMatricula(request, id):
    try:
        alumno = get_object_or_404(Alumno, id=id)
        apoderado = alumno.apoderado 

        nombre_alumno = alumno.nombre_alumno
        nombre_apoderado = apoderado.nombre_apoderado

        alumno.delete()
        apoderado.delete()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
        descripcion = f"Canceló la matrícula del alumno ({nombre_alumno})"
        fecha_hora = datetime.now()
        historial = Historial(
            rut_funcionario=usuario_actual,
            descripcion_historial=descripcion,
            tabla_afectada='Alumno',
            fecha_hora=fecha_hora,
        )
        historial.save()

        usuario_actual = Funcionario.objects.get(id=request.session['idUsuario'])
        descripcion = f"Canceló la matrícula del apoderado ({nombre_apoderado})"
        fecha_hora = datetime.now()
        historial = Historial(
            rut_funcionario=usuario_actual,
            descripcion_historial=descripcion,
            tabla_afectada='Apoderado',
            fecha_hora=fecha_hora,
        )
        historial.save()

        alumnos = Alumno.objects.select_related('curso_alumno', 'apoderado').all()
        datos = {
            'alm': alumnos,
            'r': f'La matrícula del alumno ({nombre_alumno}) y apoderado ({nombre_apoderado}) se eliminó correctamente'
        }
        return render(request, 'gestion-matriculas.html', datos)

    except Alumno.DoesNotExist:
        alumnos = Alumno.objects.select_related('curso_alumno', 'apoderado').all()
        datos = {
            'alm': alumnos,
            'r2': f'El alumno con id ({id}) no existe.'
        }
        return render(request, 'gestion-matriculas.html', datos)

    except Exception as e:
        alumnos = Alumno.objects.select_related('curso_alumno', 'apoderado').all()
        datos = {
            'alm': alumnos,
            'r2': f'Ocurrió un error inesperado: {str(e)}'
        }
        return render(request, 'gestion-matriculas.html', datos)
    
def MostrarDatosCurso(request, id):
    # Verificar sesión
    estadoSesion = request.session.get('estadoLogin')
    tipoUsuario = request.session.get('tipoUsuario')

    if not estadoSesion:
        datos = {'r2': "Debes iniciar sesión para acceder."}
        return render(request, 'login.html', datos)

    if tipoUsuario not in ["ADMIN", "DOCENTE"]:
        datos = {'r2': "No tienes permisos para acceder."}
        return render(request, 'login.html', datos)

    try:
        # Obtener el curso
        curso = get_object_or_404(Curso, id=id)
        
        # Obtener los alumnos asociados al curso
        alumnos = Alumno.objects.filter(curso_alumno=curso)
        
        # Construir la lista de apoderados y correos
        apoderados = [
            {
                'nombre': f"{alumno.apoderado.nombre_apoderado} {alumno.apoderado.apellido_apoderado}",
                'correo': alumno.apoderado.correo_apoderado,
            } 
            for alumno in alumnos
        ]

        datos = {
            'curso': curso,
            'alumnos': alumnos,
            'apoderados': apoderados,
        }
        return render(request, 'info-curso.html', datos)

    except Exception as e:
        datos = {'r2': f"Ocurrió un error inesperado: {e}"}
        return render(request, 'ver-cursos.html', datos)