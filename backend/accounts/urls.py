from django.urls import path
from . import views

urlpatterns = [
    path('sign_in_admin', views.sign_in_admin, name='sign_in_admin'),
    path('signup_patient', views.patient_signup, name="signup_patient"),
    path('sign_in_patient', views.patient_signin, name='sign_in_patient'),
    path('signup_doctor', views.doctor_signup, name="signup_doctor"),
    path('sign_in_doctor', views.doctor_signin, name='sign_in_doctor'),
    path('logout', views.logout, name='logout'),
]