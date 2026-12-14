from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Consultation
from .forms import RegistrationForm


def index(request):
    consultations = (
        Consultation.objects
        .filter(
            starts_at__gte=timezone.now(),
        )
        .select_related("teacher", "classroom", "booked_by")
        .order_by("starts_at")
    )

    return render(request, "index.html", {
        "consultations": consultations,
    })


@require_POST
@login_required(login_url="login")
def book_consultation(request, pk):
    updated = Consultation.objects.filter(
        pk=pk, is_booked=False, starts_at__gte=timezone.now(),
    ).update(is_booked=True, booked_by=request.user)
    if updated:
        messages.success(request, "Время забронировано.")
    else:
        messages.error(request, "Это время уже занято или недоступно.")
    return redirect("index")


def register(request):
    if request.user.is_authenticated:
        return redirect("index")
    form = RegistrationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("index")
    return render(request, "registration/register.html", {"form": form})
