# Sistema de Gestión Escolar y Matrículas

Aplicación web desarrollada en **Django** para la gestión administrativa y académica de una institución educativa: administración de funcionarios, cursos, matrículas de estudiantes, historial de acciones y control de acceso.

> **Estado del proyecto:** En desarrollo / modernización de interfaz (Bootstrap 5) y refactorización progresiva.

## Funcionalidades principales
- **Autenticación y control de acceso:** Inicio de sesión con RUT y contraseña, con manejo de estados/intentos de cuenta.
- **Gestión de funcionarios y usuarios:** Creación, edición, consulta y administración de cuentas (ej. `ADMIN` / `DOCENTE`).
- **Gestión de matrículas:** Registro y administración de matrículas de estudiantes y datos asociados.
- **Gestión de cursos:** Administración de cursos y organización académica.
- **Historial de acciones:** Trazabilidad y consulta de actividades registradas en el sistema.

## Stack tecnológico
- **Backend:** Python, Django
- **Base de datos:** MariaDB / MySQL (`bd_sistema_edu`), con `pymysql` / `mysqlclient`
- **Frontend:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons, SweetAlert2

## Instalación y ejecución local
1. Clona el repositorio y entra a la carpeta del proyecto:
   ```bash
   git clone [https://github.com/DiegoLlana/sistema_matriculas.git](https://github.com/DiegoLlana/sistema_matriculas.git)
   cd sistema_matriculas
