import secrets
from django.db import models

# Create your models here.
class Resource(models.Model):
    TYPE_CHOICES=[
        ('shelter', 'Shelter'),
        ('clinic', 'Clinic/Hospital'),
        ('legal', 'Legal Aid'),
        ('hotline', 'Hotline'),
        ('police', 'Police Gender Desk'),
        ('counselling', 'Counselling'),
    ]
    
    name=models.CharField(max_length=200)
    type=models.CharField(max_length=20, choices=TYPE_CHOICES)
    county=models.CharField(max_length=100)
    town=models.CharField(max_length=100, blank=True)
    phone=models.CharField(max_length=30)
    is_active=models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} ({self.get_type_display()}, {self.county})"


class Report(models.Model):
    INCIDENT_CHOICES = [
        ('physical', 'Physical'),
        ('sexual', 'Sexual'),
        ('emotional', 'Emotional'),
        ('other', 'Other'),
    ]

    case_id = models.CharField(max_length=12, unique=True, editable=False)
    incident_type = models.CharField(max_length=20, choices=INCIDENT_CHOICES)
    county = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.case_id:
            while True:
                code = 'SY-' + secrets.token_hex(3).upper()
                if not Report.objects.filter(case_id=code).exists():
                    self.case_id = code
                    break
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.case_id} ({self.incident_type}, {self.county})"
    
class Donation(models.Model):
    checkout_request_id = models.CharField(max_length=100, unique=True)
    amount = models.PositiveIntegerField()
    status = models.CharField(max_length=20, default='pending')  # pending / paid / failed
    receipt = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)    
