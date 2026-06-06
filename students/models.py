from django.db import models
from django.core.exceptions import ValidationError

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    registration_number = models.CharField(max_length=20, unique=True) 
    age = models.IntegerField()

    def clean(self):
      
        if Student.objects.exclude(pk=self.pk).filter(registration_number=self.registration_number).exists():
            raise ValidationError({'registration_number': "This registration number already exists"})

    def save(self, *args, **kwargs):
        self.full_clean()  
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.registration_number}"