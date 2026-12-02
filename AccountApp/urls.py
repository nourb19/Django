from django.urls import path

from . import views

urlpatterns = [
    path("home/<str:name>/", views.home, name="home"),
    path("specialities/", views.Listespecialities.as_view(), name="liste_specialities"),
    path("specialities/add/", views.AddSpecialityView.as_view(), name="add_speciality"),
    path("specialities/<int:id>/", views.detailspecialty, name="detail_speciality"),
]

