from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Case

@login_required
def case_library(request):
    qs=Case.objects.filter(status='published')
    q=request.GET.get('q','').strip()
    category=request.GET.get('category','').strip()
    if q:
        qs=qs.filter(Q(title_en__icontains=q)|Q(title_hi__icontains=q)|Q(code__icontains=q)|Q(short_description__icontains=q))
    if category:
        qs=qs.filter(category=category)
    if request.headers.get('HX-Request'):
        return render(request,'cases/_library_results.html',{'cases':qs})
    return render(request,'cases/library.html',{'cases':qs,'categories':Case.objects.values_list('category',flat=True).distinct()})

@login_required
def case_detail(request, slug):
    case=get_object_or_404(Case,slug=slug,status='published')
    lang=request.GET.get('lang',request.user.profile.preferred_language if hasattr(request.user,'profile') else 'both')
    return render(request,'cases/detail.html',{'case':case,'lang':lang})

# Create your views here.
