from django.urls import path
from .views import *

urlpatterns = [
    path('', courses, name="courses"),
    path('<int:id>/<int:user_id>', courses_info, name="course"),
    path('comprar-curso/<int:id>', course_catch, name="catch"),
    path('curso-comprado/<int:user_id>/<int:course_id>/', receipt, name="receipt"),
]
