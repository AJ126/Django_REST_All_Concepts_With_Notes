from django.db import models

# Create your models here.

from django.db import models

class Jobs(models.Model):

    CITY_CHOICES = [
        ('Hyderabad', 'Hyderabad'),
        ('Bangalore', 'Bangalore'),
        ('Chennai', 'Chennai'),
        ('Pune', 'Pune'),
    ]

    date = models.DateField()
    city = models.CharField(max_length=50, choices=CITY_CHOICES)
    company = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    eligibility = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.company} - {self.city}"
