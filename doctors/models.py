from django.db import models

class Doctor(models.Model):

    SPECIALIZATION_CHOICES = [
        ('Cardiologist', 'Cardiologist'),
        ('Neurologist', 'Neurologist'),
        ('Orthopedic', 'Orthopedic'),
        ('Dermatologist', 'Dermatologist'),
        ('General', 'General Physician'),
    ]

    name = models.CharField(max_length=100)

    specialization = models.CharField(
        max_length=50,
        choices=SPECIALIZATION_CHOICES
    )

    experience = models.IntegerField()

    phone = models.CharField(max_length=15)

    email = models.EmailField()

    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        return self.name