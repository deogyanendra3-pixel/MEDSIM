from django.db import models
from django.contrib.auth.models import User

class UserProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content_type = models.CharField(max_length=30)
    object_id = models.PositiveIntegerField()
    completion_status = models.CharField(max_length=20, default='started')
    updated_at = models.DateTimeField(auto_now=True)

# Create your models here.
