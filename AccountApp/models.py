from django.db import models
from django.template.backends import django
import from django.contrib.auth.models import AbstractUser
django.core.validators import MinLengthValidator, MaxLengthValidator
from django.utils import timezone 
from djaango.core.exceptions import ValidationError
# Create your models here.
class User(AbstractUser):
    pass 

class Speciality (models.Model):
    name = models.CharField (max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class Doctor (user):
    related_name="doctors"
    license_number = models.CharField (max_length=6, unique=True, validators=[MinLengthValidator(6), MaxLengthValidator(6)])
    phone = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    #autre methode: specialities = models.ManyToManyField("AccountApp.Speciality, 
    specialities = models.ManyToManyField(Speciality, related_name='doctors')

def validate_birth_date(v):
    if v > timezone.now().date():
        raise ValidationError("La date de naissance ne peut pas être dans le futur.")    
class Patient (user):
    national_id = models.CharField (max_length=8, unique=True, validators=[validate_birth_date)

    phone = models.CharField(max_length=8)
    birth_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
