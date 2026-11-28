from django.contrib import admin
from .models import StatisticsTopic

@admin.register(StatisticsTopic)
class StatisticsTopicAdmin(admin.ModelAdmin):
    list_display=('title_en','title_hi','slug')

# Register your models here.
