from django.db import models
from django.contrib.auth.models import User
from cases.models import Case

class SimulationSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    case = models.ForeignKey(Case, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='active')
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    state = models.JSONField(default=dict, blank=True)
    score = models.PositiveIntegerField(default=0)

class SimulationMessage(models.Model):
    session = models.ForeignKey(SimulationSession, related_name='messages', on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=[('student','Student'),('patient','Patient'),('system','System'),('faculty','Faculty')])
    message = models.TextField()
    metadata = models.JSONField(default=dict, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

# Create your models here.
