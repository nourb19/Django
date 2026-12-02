from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Doctor, Specialty


def home(request, name):
    return HttpResponse(f"hello {name}")


# Liste des spécialités (vue basée sur une classe)
class Listespecialities(ListView):
    model = Specialty
    template_name = "account/liste.html"
    context_object_name = "specialties"


# Ajout d'une spécialité
class AddSpecialityView(CreateView):
    model = Specialty
    fields = ["name"]
    template_name = "account/form.html"
    success_url = reverse_lazy("liste_specialities")


# Détail d'une spécialité + ses médecins
def detailspecialty(request, id):
    try:
        speciality = Specialty.objects.get(id=id)
    except Specialty.DoesNotExist:
        return HttpResponse("Spécialité introuvable", status=404)
    liste_doctor = Doctor.objects.filter(specialties=speciality)
    return render(request, "account/detail.html", {"spec": speciality, "liste": liste_doctor})