# Sistema de Gestión Escolar y Matrículas

Aplicación web desarrollada con **Python y Django** para la administración de procesos académicos y administrativos de una institución educativa.

El sistema permite gestionar matrículas, estudiantes, apoderados, cursos y funcionarios, incorporando mecanismos de autenticación, control de acceso basado en roles y registro de actividades para mantener la trazabilidad de las operaciones realizadas.

> **Estado del proyecto:** En desarrollo (WIP). Actualmente se encuentra en un proceso de modernización de interfaz, refactorización de vistas y mejoras en la estructura del proyecto.

---

## Tabla de contenidos

- [Características](#-características)
- [Tecnologías utilizadas](#-tecnologías-utilizadas)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Requisitos previos](#-requisitos-previos)
- [Instalación](#-instalación)
- [Configuración de la base de datos](#-configuración-de-la-base-de-datos)
- [Primer acceso](#-primer-acceso)
- [Roadmap](#-roadmap)
- [Estado y consideraciones](#-estado-y-consideraciones)

---

## Características

### Autenticación y seguridad
- Inicio de sesión mediante RUT y contraseña.
- Administración del estado de las cuentas de usuario.
- Suspensión automática de cuentas ante intentos fallidos de autenticación.

### Gestión de usuarios y permisos
- Administración de funcionarios y cuentas de usuario.
- Control de acceso basado en roles.
- Perfiles diferenciados para administradores (`ADMIN`) y docentes (`DOCENTE`).

### Gestión académica
- Registro y administración de estudiantes.
- Gestión de apoderados.
- Administración de matrículas y asignación de estudiantes a cursos.
- Creación, edición y consulta de cursos.
- Asignación de docentes y jefaturas.

### Trazabilidad y auditoría
- Registro de acciones realizadas dentro del sistema.
- Consulta del historial de actividades.
- Seguimiento de operaciones para facilitar la auditoría interna.

---

## Tecnologías utilizadas

| Categoría | Tecnologías |
|:--|:--|
| Lenguaje | Python 3 |
| Framework backend | Django |
| Base de datos | MariaDB / MySQL |
| Conectividad | PyMySQL / mysqlclient |
| Frontend | HTML5, CSS3, JavaScript |
| Framework CSS | Bootstrap 5.3 |
| Iconografía | Bootstrap Icons |
| Alertas | SweetAlert2 |
| Tipografía | Google Fonts (Manrope) |
| Control de versiones | Git / GitHub |

---

## Estructura del proyecto

```text
sistema_matriculas/
│
├── institucion/
│   ├── migrations/          # Migraciones de la base de datos
│   ├── static/              # Archivos estáticos
│   ├── templates/           # Plantillas HTML
│   │
│   ├── admin.py             # Configuración del administrador Django
│   ├── models.py            # Modelos de datos
│   └── views.py             # Vistas y lógica de aplicación
│
├── sistema/
│   ├── settings.py          # Configuración del proyecto
│   ├── urls.py              # Enrutamiento principal
│   └── wsgi.py              # Punto de entrada WSGI
│
├── .gitignore
├── manage.py
└── README.md
```

---

## Requisitos previos

Antes de ejecutar el proyecto, asegúrate de contar con las siguientes herramientas:

- **Python:** 3.12 o superior.
- **MariaDB o MySQL:** servidor de base de datos.
- **Git:** para clonar el repositorio.
- **pip:** administrador de paquetes de Python.

Se recomienda utilizar un entorno virtual para mantener aisladas las dependencias del proyecto.

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/DiegoLlana/sistema_matriculas.git

cd sistema_matriculas
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install django pymysql mysqlclient
```

> Actualmente, las dependencias se instalan manualmente. La incorporación de un archivo `requirements.txt` se encuentra contemplada en el roadmap.

---

## Configuración de la base de datos

El proyecto utiliza MariaDB / MySQL como sistema de gestión de bases de datos.

Para configurar el entorno local:

1. Iniciar el servicio de MariaDB o MySQL.
2. Crear una base de datos llamada `bd_sistema_edu`.
3. Utilizar el cotejamiento `utf8mb4_general_ci`.
4. Revisar los parámetros de conexión definidos en `sistema/settings.py`.

La configuración de desarrollo actual utiliza los siguientes parámetros predeterminados:

| Parámetro | Valor |
|:--|:--|
| Motor | MySQL |
| Base de datos | `bd_sistema_edu` |
| Host | `localhost` |
| Puerto | `3306` |
| Usuario | `root` |
| Contraseña | Sin contraseña |

**Importante:** Estos parámetros corresponden a una configuración local de desarrollo. No se recomienda utilizar credenciales predeterminadas en entornos de producción.

---

## Ejecución del proyecto

Una vez configurada la base de datos, ejecutar las migraciones:

```bash
python manage.py migrate
```

Iniciar el servidor de desarrollo:

```bash
python manage.py runserver
```

La aplicación estará disponible en:

```text
http://127.0.0.1:8000/
```

---

## Primer acceso

En una instalación desde cero, la tabla de funcionarios no contiene usuarios iniciales.

Para habilitar el primer acceso administrativo, es necesario crear un registro inicial en la tabla `institucion_funcionario`.

Por ejemplo, mediante phpMyAdmin o la consola SQL:

```sql
INSERT INTO institucion_funcionario (
    rut_funcionario,
    nombre,
    apellido,
    password,
    tipo,
    correo,
    estado,
    area,
    jefatura,
    clase_jefatura
) VALUES (
    'admin',
    'Administrador',
    'Sistema',
    '123',
    'ADMIN',
    'admin@institucion.cl',
    'ACTIVO',
    '',
    '',
    ''
);
```

Las credenciales iniciales serán:

| Campo | Valor |
|:--|:--|
| Usuario (RUT) | `admin` |
| Contraseña | `123` |

> **Advertencia de seguridad:** Este procedimiento corresponde exclusivamente al estado actual del proyecto. La gestión de contraseñas se encuentra pendiente de migración al sistema de hashing nativo de Django. No utilizar estas credenciales ni este procedimiento en un entorno de producción.

---

## Roadmap

Las siguientes tareas representan las mejoras implementadas y los objetivos pendientes del proyecto.

### Interfaz y experiencia de usuario
- [x] Modernización de la interfaz de inicio de sesión mediante Bootstrap 5.
- [x] Incorporación de soporte para tema claro y oscuro en el inicio de sesión.
- [x] Unificación de plantillas mediante herencia (`base.html` y `base-auth.html`).
- [ ] Modernización visual de los módulos internos:
  - [ ] Matrículas.
  - [ ] Cursos.
  - [ ] Funcionarios.
  - [ ] Historial de actividades.

### Arquitectura y mantenimiento
- [ ] Implementación de `requirements.txt`.
- [ ] Incorporación de variables de entorno mediante `.env`.
- [ ] Refactorización progresiva de vistas y plantillas.
- [ ] Mejoras en la organización y mantenibilidad del código.

### Seguridad
- [ ] Migración del almacenamiento de contraseñas al sistema de hashing nativo de Django (`make_password` / `check_password`).
- [ ] Revisión de los mecanismos de autenticación y control de acceso.
- [ ] Separación de credenciales y parámetros sensibles de la configuración del proyecto.

---

## Estado y consideraciones

Este proyecto se encuentra en desarrollo y modernización progresiva.

Algunas funcionalidades y componentes corresponden a una implementación anterior, mientras que otros están siendo refactorizados para mejorar su mantenibilidad, seguridad y experiencia de usuario.

Las funcionalidades descritas representan el alcance actual del sistema y no necesariamente una versión final de producción.

---

**Desarrollado con Python y Django.**

[GitHub Repository](https://github.com/DiegoLlana/sistema_matriculas)
