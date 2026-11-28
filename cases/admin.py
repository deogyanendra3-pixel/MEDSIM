from django.contrib import admin
from .models import Case, CaseSection

class CaseSectionInline(admin.TabularInline):
    model=CaseSection
    extra=1

@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display=('code','title_en','category','status','updated_at')
    list_filter=('status','category','age_group')
    search_fields=('code','title_en','title_hi')
    prepopulated_fields={'slug':('title_en',)}
    inlines=[CaseSectionInline]

@admin.register(CaseSection)
class CaseSectionAdmin(admin.ModelAdmin):
    list_display=('case','order','heading_en','content_type')

# Register your models here.
