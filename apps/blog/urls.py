from django.urls import path
from .views import *

urlpatterns = [
    path('', blog, name="blog"),
    path('post/<int:id>/', blog_info, name="post-info"),
    path("post/<int:post_id>/comment/", add_comment, name="add_comment"),
    path("usuario/<int:user_id>/publicaciones/", my_post, name="my_post"),
    path('crear-publicacion/', post, name="post"),
]
