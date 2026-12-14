from datetime import datetime, time, timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from main.models import Classroom, Consultation, Teacher


class Command(BaseCommand):
    help = "Заполняет базу примерами учителей, аудиторий и консультаций."

    @transaction.atomic
    def handle(self, *args, **options):
        tomorrow = timezone.localdate() + timedelta(days=1)
        examples = [
            ("Анна Иванова", "Математика", "101", 14),
            ("Иван Петров", "Физика", "202", 15),
            ("Мария Смирнова", "Русский язык", "103", 16),
        ]
        created_count = 0

        for name, subject, number, hour in examples:
            teacher, _ = Teacher.objects.get_or_create(name=name)
            classroom, _ = Classroom.objects.get_or_create(number=number)

            for day in range(3):
                starts_at = timezone.make_aware(
                    datetime.combine(tomorrow + timedelta(days=day), time(hour))
                )
                _, created = Consultation.objects.get_or_create(
                    teacher=teacher,
                    classroom=classroom,
                    subject=subject,
                    starts_at=starts_at,
                    defaults={"is_booked": False, "class_num": 9 + day},
                )
                created_count += int(created)

        self.stdout.write(self.style.SUCCESS(
            f"Готово. Создано консультаций: {created_count}."
        ))
