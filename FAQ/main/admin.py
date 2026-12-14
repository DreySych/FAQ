from django.contrib import admin

from .models import Classroom, Consultation, Student, Teacher

admin.site.register([Teacher, Classroom, Consultation, Student])
