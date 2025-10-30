from django.db import models

class Pupil(models.Model):
    name = models.CharField("Name", max_length=50)
    email = models.EmailField("Email", max_length=254)
    phone_number = models.BigIntegerField("Phone Number")
    dob = models.DateField("Date of birth")
    
class Teacher(models.Model):
    name = models.CharField("Name", max_length=50)
    email = models.EmailField("Email", max_length=254)
    phone_number = models.BigIntegerField("Phone Number")
    subject = models.CharField("Subject", max_length=50)


    def __str__(self):
        return self.name
