from django.db import models
from django.contrib.auth.models import User

from datetime import date

# Create your models here.


#user = models.OneToOneField(settings.AUTH_USER_MODEL)

class patient(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    
    is_patient = models.BooleanField(default=True)

    name = models.CharField(max_length = 50)
    dob = models.DateField()
    address = models.CharField(max_length = 100)
    mobile_no = models.CharField(max_length = 15)
    gender = models.CharField(max_length = 10)

    
    @property
    def age(self):
        today = date.today()
        db = self.dob
        age = today.year - db.year
        if today.month < db.month or today.month == db.month and today.day < db.day:
            age -= 1
        return age 


class disease_info(models.Model):
    """Model to store disease information for predictions"""
    diseasename = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    precaution = models.TextField(blank=True)
    medications = models.TextField(blank=True)
    workout = models.TextField(blank=True)
    diets = models.TextField(blank=True)
    
    def __str__(self):
        return self.diseasename
    
    class Meta:
        verbose_name = "Disease Information"
        verbose_name_plural = "Disease Information"