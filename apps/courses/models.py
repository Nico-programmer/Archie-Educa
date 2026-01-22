from django.db import models
from apps.accounts.models import CustomUser
import datetime

class Courses(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="Master")
    image = models.ImageField(upload_to="courses", verbose_name="Imagen")
    title = models.CharField(max_length=50, verbose_name="Titulo")
    description = models.TextField(max_length=1000, verbose_name="Descripción")
    form = models.URLField(blank=True, null=True, verbose_name="Formulario")
    price = models.DecimalField(decimal_places=2, max_digits=10, blank=True, null=True)
    
    def __str__(self):
        return self.title
    
class CoursesUrl(models.Model):
    courses = models.ForeignKey(Courses, on_delete=models.CASCADE, related_name="Cours")
    text = models.CharField(max_length=500, verbose_name="Texto")
    url = models.URLField(verbose_name="Links")

    def __str__(self):
        return self.text
    
class Receipt(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="buyer")
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, related_name="course_catch")
    name = models.CharField(verbose_name="Nombre estudiante")
    email = models.EmailField(verbose_name="Correo electronico")
    file = models.FileField(upload_to="receipt", verbose_name="comprobante")

    def __str__(self):
        return self.email
    
class Certificate(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="apprentice")
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, related_name="course")
    code = models.CharField(max_length=20, unique=True, verbose_name="Código de certificado")
    date_issued = models.DateField(default=datetime.date.today, verbose_name="Fecha de emisión")
    title = models.CharField(max_length=50, verbose_name="Titulo")
    text = models.TextField(max_length=500, verbose_name="Descripcion")

    def __str__(self):
        return f'{self.title} - {self.user.username}'
    
class Saving(models.Model):
    SAVING_CHOICES = (
        ('yes', 'Yes'),
        ('no', 'No')
    )

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="user_accept")
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, related_name="course_accept")
    saving = models.CharField(max_length=4, choices=SAVING_CHOICES, default="No")