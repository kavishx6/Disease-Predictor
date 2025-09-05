from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path('patient_ui', views.patient_ui, name='patient_ui'),
    path('doctor_ui', views.doctor_ui, name='doctor_ui'),
]
