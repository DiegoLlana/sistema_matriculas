from django.db import models

class Funcionario(models.Model):
   rut_funcionario = models.CharField(max_length=10)
   nombre = models.CharField(max_length=50)
   apellido = models.CharField(max_length=50)
   password = models.CharField(max_length=50)
   tipo = models.CharField(max_length=15)
   correo = models.EmailField(max_length=254)
   estado = models.TextField(max_length=15)
   area = models.CharField(max_length=15)
   jefatura = models.TextField(max_length=15)
   clase_jefatura = models.CharField(max_length=3)

   def __str__(self):
      return self.rut_funcionario

class Historial(models.Model):
   rut_funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
   descripcion_historial = models.CharField(max_length=50)
   tabla_afectada = models.CharField(max_length=50)
   fecha_hora = models.DateTimeField()

class Apoderado(models.Model):
   rut_apoderado = models.CharField(max_length=10)
   nombre_apoderado = models.CharField(max_length=50)
   apellido_apoderado = models.CharField(max_length=50)
   correo_apoderado = models.EmailField(max_length=254)
   nacionalidad_apoderado = models.CharField(max_length=50)
   edad_apoderado = models.IntegerField()

class Curso(models.Model):
   funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
   curso = models.CharField(max_length=3)

class Alumno(models.Model):
   rut_alumno = models.CharField(max_length=10)
   nombre_alumno = models.CharField(max_length=50)
   apellido_alumno = models.CharField(max_length=50)
   nacionalidad_alumno = models.CharField(max_length=50)
   edad_alumno = models.IntegerField()
   promedio_alumno = models.IntegerField()
   curso_alumno = models.ForeignKey(Curso, on_delete=models.CASCADE)
   apoderado = models.ForeignKey(Apoderado, on_delete=models.CASCADE)