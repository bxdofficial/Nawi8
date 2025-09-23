from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLES = (
        ('admin','Admin'),
        ('manager','Manager'),
        ('employee','Employee'),
        ('customer','Customer')
    )
    role = models.CharField(max_length=20, choices=ROLES, default='customer')
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    lat = models.FloatField(null=True, blank=True)
    lng = models.FloatField(null=True, blank=True)
