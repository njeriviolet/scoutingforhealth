from django.db import models

# Create your models here.

from django.db import models

class Donation(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=5)
    role = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Donor(models.Model):
    last_donation = models.DateField()
    availability = models.CharField(max_length=10)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.city

class Recipient(models.Model):
    hospital_name = models.CharField(max_length=255)
    units_needed = models.IntegerField()
    urgency_level = models.CharField(max_length=20)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.hospital_name

