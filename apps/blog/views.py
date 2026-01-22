from django.shortcuts import render, redirect
from .models import *
from django.db.models import Count
# Comentarios en Django
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.utils import timezone

import json

def blog(request):
    posts = Post.objects.annotate(comment_count=Count('comentarios'))

    context = {'post': posts}
    return render(request, 'blog.html', context)

def blog_info(request, id):
    post = Post.objects.get(pk=id)
    return render(request, "blog_info.html", {'post': post})

@login_required(login_url="/usuario/iniciar-sesion/")
def post(request):
    message = ""

    if request.method == "POST":
        user = request.POST.get("user_id")
        title = request.POST.get("title")
        description = request.POST.get("description")

        # Imagen viene de request.FILES, no de POST
        img = request.FILES.get("img", None)
        file = request.FILES.get("file", None)
        url = request.POST.get("url", None)

        # Buscamos el usuario
        user_id = CustomUser.objects.get(pk=user)

        # Crear el registro con valores opcionales
        Post.objects.create(
            user = user_id,
            title = title,
            description = description,
            image = img if img else None,
            file = file if file else None,
            url = url if url else None
        )

        message = "Se creó correctamente la publicación."

    return render(request, 'post.html', {'message': message})

from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import CommentPost, Post
import json

@login_required(login_url="/usuario/iniciar-sesion/")
def add_comment(request, post_id):
    if request.method == "POST":
        data = json.loads(request.body)
        post = Post.objects.get(id=post_id)
        comment = CommentPost.objects.create(
            post=post,
            user=request.user,
            text=data["text"],
            date=timezone.now().date()
        )
        return JsonResponse({
            "user": comment.user.username,
            "text": comment.text,
            "date": comment.date.strftime("%d %b %Y"),
        })
    return JsonResponse({"error": "Método no permitido"}, status=400)

@login_required(login_url="/usuario/iniciar-sesion/")
def my_post(request, user_id):
    post = Post.objects.filter(user=user_id)
    return render(request, 'user/my_post.html', {'post': post})