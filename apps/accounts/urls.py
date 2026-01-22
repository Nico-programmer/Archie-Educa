from django.urls import path
from .views import *

urlpatterns = [
    path('iniciar-sesion/', login_view, name="login"),
    path('crear-cuenta/', register_view, name="register"),
    path('cerrar-sesion/', logout_view, name="logout"),
]
