from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from .models import StatisticsTopic

@login_required
def statistics_lab(request):
    topics=StatisticsTopic.objects.all()
    return render(request,'statistics/lab.html',{'topics':topics})

@login_required
def calculator_api(request, kind):
    def number(name, default=None):
        try: return float(request.GET[name])
        except (KeyError,TypeError,ValueError): return default
    if kind=='prasad':
        income=number('income')
        family=number('family')
        if income is None or family is None or family <= 0:
            return JsonResponse({'error':'Monthly family income and family members are required.'},status=400)
        pci=income/family
        category='I' if pci>=2500 else 'II' if pci>=1250 else 'III' if pci>=1000 else 'IV' if pci>=500 else 'V'
        return JsonResponse({'per_capita':round(pci,2),'category':category,'warning':'Historical teaching example; not an official current classification. Verify CPI-IW reference month and approval before use.'})
    if kind=='screening':
        tp=number('tp',0); fn=number('fn',0); fp=number('fp',0); tn=number('tn',0)
        sensitivity=(100*tp/(tp+fn)) if tp+fn else 0
        specificity=(100*tn/(tn+fp)) if tn+fp else 0
        return JsonResponse({'sensitivity':round(sensitivity,2),'specificity':round(specificity,2),'formula':'Sensitivity = TP/(TP+FN) × 100; Specificity = TN/(TN+FP) × 100'})
    return JsonResponse({'error':'Unknown calculator'},status=404)

# Create your views here.
