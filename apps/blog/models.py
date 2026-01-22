from django.db import models
import datetime
from apps.accounts.models import CustomUser


class Post(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="usuarios")
    title = models.CharField(max_length=100, verbose_name="titulo")
    description = models.TextField(max_length=1000, verbose_name="descripcion")
    image = models.ImageField(upload_to="posts", verbose_name="imagen", blank=True, null=True)
    file = models.FileField(blank=True, null=True, upload_to="doccument_post")
    url = models.URLField(blank=True, null=True)
    date = models.DateField(default=datetime.date.today)

    def __str__(self):
        return f"{self.title} - {self.date}"
    
    class Meta:
        verbose_name = "Publicación"
        verbose_name_plural = "Publicaciones"


class CommentPost(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comentarios")
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="comentarios_usuario")
    text = models.TextField(max_length=500, verbose_name="Comentario")
    date = models.DateField(default=datetime.date.today)

    def __str__(self):
        return f'{self.post} ({self.user}) - {self.text}'
    
    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"


class ResponseComment(models.Model):
    comment = models.ForeignKey(CommentPost, on_delete=models.CASCADE, related_name="respuestas")
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="respuestas_usuario")
    text = models.CharField(max_length=500, verbose_name="Respuesta")
    date = models.DateField(default=datetime.date.today)

    def __str__(self):
        return f'{self.comment} ({self.user}) - {self.text}'
    
    class Meta:
        verbose_name = "Respuesta"
        verbose_name_plural = "Respuestas"