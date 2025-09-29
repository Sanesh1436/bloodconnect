from django.db import models

BLOOD_GROUPS = [
    ('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'),
    ('O+', 'O+'), ('O-', 'O-'), ('AB+', 'AB+'), ('AB-', 'AB-'),
]

class Donor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    city = models.CharField(max_length=100)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.blood_group})"

class BloodRequest(models.Model):
    patient_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    blood_group_needed = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    city = models.CharField(max_length=100)
    reason = models.TextField()

    def __str__(self):
        return f"{self.patient_name} - {self.blood_group_needed}"
