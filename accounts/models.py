from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = [('student','Student'),('researcher','Researcher'),('faculty','Faculty / Author'),('reviewer','Reviewer'),('admin','Administrator')]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    preferred_language = models.CharField(max_length=5, choices=[('en','English'),('hi','हिंदी'),('both','Both')], default='both')

    def __str__(self):
        return f"{self.user.username} ({self.role})"

# Create your models here.
