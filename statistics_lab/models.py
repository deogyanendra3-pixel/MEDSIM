from django.db import models

class StatisticsTopic(models.Model):
    slug = models.SlugField(unique=True)
    title_en = models.CharField(max_length=120)
    title_hi = models.CharField(max_length=120)
    concept_en = models.TextField()
    concept_hi = models.TextField(blank=True)
    formula = models.CharField(max_length=255, blank=True)
    assumptions = models.TextField(blank=True)
    report_text = models.TextField(blank=True)

# Create your models here.
