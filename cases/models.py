from django.db import models
from django.contrib.auth.models import User

class Case(models.Model):
    STATUS = [('draft','Draft'),('review','In review'),('approved','Approved'),('published','Published')]
    code = models.CharField(max_length=30, unique=True)
    title_en = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=80, default='Clinicosocial / family')
    case_type = models.CharField(max_length=80, default='Family and index case study')
    short_description = models.TextField(blank=True)
    difficulty = models.CharField(max_length=20, default='Intermediate')
    estimated_minutes = models.PositiveIntegerField(default=45)
    age_group = models.CharField(max_length=40, default='Under-five')
    setting = models.CharField(max_length=120, default='Rural field practice area')
    status = models.CharField(max_length=20, choices=STATUS, default='draft')
    source_document = models.CharField(max_length=255, blank=True)
    source_version = models.CharField(max_length=80, blank=True)
    learning_objectives = models.JSONField(default=list, blank=True)
    created_by = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return f"{self.code} — {self.title_en}"

class CaseSection(models.Model):
    TYPES = [('text','Text'),('table','Table'),('callout','Callout'),('timeline','Timeline')]
    case = models.ForeignKey(Case, related_name='sections', on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)
    section_key = models.CharField(max_length=80)
    heading_en = models.CharField(max_length=255)
    heading_hi = models.CharField(max_length=255, blank=True)
    content_en = models.TextField(blank=True)
    content_hi = models.TextField(blank=True)
    content_type = models.CharField(max_length=20, choices=TYPES, default='text')
    table_data = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ['order']

# Create your models here.
