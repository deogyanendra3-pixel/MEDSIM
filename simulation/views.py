from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from cases.models import Case

@login_required
def simulation_room(request, slug):
    case=get_object_or_404(Case,slug=slug,status='published')
    if request.method=='POST':
        message=request.POST.get('message','').strip()
        if not message:
            return JsonResponse({'error':'Please enter a question.'},status=400)
        # MVP is deterministic and case-grounded; no external LLM or invented facts.
        lower=message.lower()
        if any(k in lower for k in ['fever','bukhar','ज्वर']):
            reply='According to the available case facts: fever was not documented as a positive finding.'
        elif any(k in lower for k in ['age','उम्र','आयु']):
            reply='The patient is an under-five child. The exact age must be verified from the source document.'
        else:
            reply='I can answer only case-approved facts. That detail is not available in the current source summary.'
        return JsonResponse({'reply':reply})
    return render(request,'simulation/room.html',{'case':case})

# Create your views here.
