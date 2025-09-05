from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import auth

# Create your views here.

def logout(request):
    """Legacy logout view"""
    auth.logout(request)
    return HttpResponse("Logged out. Please use the React frontend.")

def sign_in_admin(request):
    """Legacy admin signin view"""
    return HttpResponse("Please use Django admin interface.")

def patient_signup(request):
    """Legacy patient signup view"""
    return HttpResponse("Please use the React frontend for signup.")

def patient_signin(request):
    """Legacy patient signin view"""
    return HttpResponse("Please use the React frontend for login.")

def doctor_signup(request):
    """Legacy doctor signup view"""
    return HttpResponse("Doctor functionality has been removed.")

def doctor_signin(request):
    """Legacy doctor signin view"""
    return HttpResponse("Doctor functionality has been removed.")
