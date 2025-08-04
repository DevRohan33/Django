from django.db import models

# Create your models here.

class Information(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    
    full_name =models.CharField(max_length=100, null=False)
    email =models.EmailField(max_length=100, null=False)
    phone = models.BigIntegerField(max_length=12, null=False)
    dob = models.DateField()
    gender = models.CharField(choices=GENDER_CHOICES)
    address = models.TextField()

    def __str__(self):
        return self.full_name