import re
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import CustomUser

# Iniciar sesión
def login_view(request):
    # Cargar mensajes
    message = ""

    # Validamos el formulario
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            message = "¡Usuario o contraseña invalidados!"
            return redirect("home")
        else:
            message = "¡Usuario o contraseña invalidados!"

    return render(request, "login.html", {'message': message})

def register_view(request):
    message = ""

    if request.method == 'POST':
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        password_confirm = request.POST["password_confirm"]

        # Validar nombre de usuario
        if CustomUser.objects.filter(username=username).exists():
            message = 'El nombre de usuario ya existe!'
            return render(request, 'register.html', {'message': message})
        
        if len(username) < 6 or not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", username):
            message = "El nombre de usuario debe tener mínimo 6 caracteres y al menos un símbolo especial."
            return render(request, 'register.html', {'message': message})
        
        # Validar correo
        if CustomUser.objects.filter(email=email).exists():
            message = "El correo ya existe"
            return render(request, 'register.html', {'message': message})
        
        # Validar contraseña
        if password != password_confirm:
            message = "Las contraseñas no coinciden"
            return render(request, 'register.html', {'message': message})
        
        if len(password) < 8 or not re.search(r'[A-Z]', password) or not re.search(r'[a-z]', password) or not re.search(r'\d', password) or not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
            message = "La contraseña debe tener mínimo 8 caracteres, una mayúscula, una minúscula, un número y un símbolo especial."
            return render(request, 'register.html', {'message': message})
        
        # Crear usuario
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_staff=False,
            is_superuser=False
        )

        message = "Usuario creado exitosamente"
        return redirect("login")

    return render(request, 'register.html', {'message': message})

@login_required(login_url="/usuario/iniciar-sesion/")
def logout_view(request):
    logout(request)
    return redirect("home")