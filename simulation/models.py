from django.db import models
from django.contrib.auth.models import User
from cases.models import Case

class SimulationSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    case = models.ForeignKey(Case, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='active')
    started_at = models.DateTimeField(auto_now_add=True)

# Create your models here.
