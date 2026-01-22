from django.db import models

class Resource(models.Model):
    TYPE_CHOICES = [
        ('movie', 'Video'),
        ('game', 'Juego'),
    ]

    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name="Tipo")
    enlace = models.TextField(blank=True, null=True, verbose_name="Enlace del recurso (formato HTML)")
    date = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")

    def __str__(self):
        return self.title