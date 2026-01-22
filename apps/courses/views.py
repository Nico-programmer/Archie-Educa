from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from .models import *
from apps.accounts.models import CustomUser
from django.contrib.auth.decorators import login_required

@login_required(login_url="/usuario/iniciar-sesion/")
def courses(request):
    courses = Courses.objects.all()
    content = {'courses': courses}
    return render(request, "courses.html", content)

@login_required(login_url="/usuario/iniciar-sesion/")
def courses_info(request, id, user_id):
    courses_id = Courses.objects.get(pk=id)
    coursesUrl = CoursesUrl.objects.filter(courses=courses_id)

    try:
        course_accept = Saving.objects.get(user=user_id, course=courses_id)
    except Saving.DoesNotExist:
        course_accept = None


    context = {
        'c': courses_id,
        'cl': coursesUrl,
        'p': course_accept
    }
    return render(request, 'courses_info.html', context)

@login_required(login_url="/usuario/iniciar-sesion/")
def course_catch(request, id):
    course = Courses.objects.get(pk=id)
    return render(request, 'catch/courses_catch.html', {'c': course})

@login_required(login_url="/usuario/iniciar-sesion/")
def receipt(request, user_id, course_id):
    if request.method == 'POST':
        user = get_object_or_404(CustomUser, pk=user_id)
        course = get_object_or_404(Courses, pk=course_id)
        name = request.POST.get("name")
        email = request.POST.get("email")  # correo del usuario
        file = request.FILES.get("file")

        # Crear el comprobante en la base de datos
        receipt_obj = Receipt.objects.create(
            user=user,
            course=course,
            name=name,
            email=email,
            file=file
        )

        # --- Envío de correo ---
        subject = f"Nuevo comprobante de pago - {course.title}"
        message = f"""
        Se ha enviado un nuevo comprobante de pago.

        🧑 Usuario: {name} ({user.id})
        📧 Correo: {email}
        📘 Curso: {course.title} ({course.id})
        💾 Archivo: {file.name if file else 'Ninguno'}

        Verifica el comprobante en el panel de administración aquí: http://localhost:8000/admin/courses/receipt/ (recuerda ser administrador o solicitarlo al servicio@archieedu.com)
        """

        # correo receptor (por ejemplo el administrador o soporte)
        receptor = "nicolas.paulo.vega06@gmail.com"  # <- cámbialo al correo que debe recibir el aviso

        try:
            send_mail(
                subject,
                message,
                email,        # el remitente será el usuario del formulario
                [receptor],   # destinatario del correo
                fail_silently=False,
            )
        except Exception as e:
            print("Error al enviar correo:", e)

    return redirect('courses')