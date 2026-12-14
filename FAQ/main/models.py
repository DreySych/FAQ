from django.db import models
from django.conf import settings


class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    class_num = models.PositiveSmallIntegerField(choices=[(9, "9"), (10, "10"), (11, "11")])

    def __str__(self):
        return self.user.username


class Teacher(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Classroom(models.Model):
    number = models.CharField(max_length=20)

    def __str__(self):
        return self.number


class Consultation(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    starts_at = models.DateTimeField()
    is_booked = models.BooleanField(default=False)
    booked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
        null=True, blank=True, related_name="consultations",
    )
    class_num = models.PositiveSmallIntegerField(
        choices=[(9, "9"), (10, "10"), (11, "11")], default=9,
    )

    def __str__(self):
        return f"{self.subject} — {self.teacher}"
