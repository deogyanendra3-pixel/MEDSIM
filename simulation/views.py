from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST
from django.utils import timezone
from cases.models import Case
from .models import SimulationSession, SimulationMessage

KNOWN_ANSWERS = [
    (('age','old','उम्र','आयु'),'Rohan is 2 years 4 months old (28 completed months).'),
    (('name','नाम'), 'The child is Master Rohan, a pseudonym.'),
    (('stool','motion','loose','डायरिया','दस्त'), 'He started passing loose watery stools on 12 September. It increased to about 10 stools in the last 24 hours, without blood or mucus.'),
    (('vomit','उल्टी'), 'He has had vomiting since 13 September, 4 episodes in the last 24 hours. It is non-bilious and non-projectile.'),
    (('fever','temperature','बुखार','ज्वर'), 'Low-grade intermittent fever began on 13 September, associated with no chills or rigors. Temperature in the OPD was 100.2 °F.'),
    (('urine','पेशाब'), 'He passed urine only twice in the last 12 hours; it was scanty and dark yellow.'),
    (('drink','thirst','प्यास'), 'He drinks eagerly and is thirsty.'),
    (('treatment','medicine','syrup','उपचार'), 'At home, rice water and plain water were given; milk and dal were stopped. ORS and zinc were not given. A village practitioner gave an unnamed pink syrup in 2 doses without benefit.'),
    (('food','meal','diet','milk','dal','egg','खाना','दूध','अंड'), 'Usual diet is low in calories and quality protein: 516 kcal and 11.3 g protein daily. Milk and dal were withheld during illness due to the belief that they worsen diarrhoea.'),
    (('breast','feeding','स्तनपान'), 'Breastfeeding started within 1 hour and exclusive breastfeeding lasted only 4 months. It continued until 20 months. Complementary feeding began at 8 months.'),
    (('immun','टीका','vaccin'), 'Primary immunisation up to 9 months is complete. MR-2, DPT booster-1, OPV booster and two scheduled vitamin A doses are overdue.'),
    (('family','income','class','SES','परिवार','आय'), 'The six-member three-generation family has a total monthly income of Rs 11,500. Per capita income is Rs 1,917. Modified B.G. Prasad class is IV (upper lower); Kuppuswamy score is 8 (Class IV).'),
    (('water','handwash','soap','पानी','हाथ'), 'Drinking water is stored in an uncovered earthen pot and drawn by dipping a glass. Hands are washed with plain water, not soap.'),
    (('toilet','stool','latrine','शौच'), 'Rohan passes stool in the courtyard; the stool is scooped with a stick and thrown on the waste heap.'),
    (('house','ventilation','lighting','overcrowd','घर','रोशनी'), 'The semipucca house has two rooms, no cross-ventilation, inadequate natural light in Room 2, 33 sq ft per person, and overcrowding.'),
    (('contact','neighbour','संपर्क'), 'A 3-year-old neighbour who shares the hand pump and plays with Rohan had loose stools 4 days earlier.'),
]

EXAM_FINDINGS = {
    'general': 'General appearance: thin, irritable and restless but consolable and alert. No drowsiness or convulsion.',
    'dehydration': 'Eyes sunken; drinks eagerly; skin pinch goes back within 2 seconds; restless/irritable. With two or more signs, this is some dehydration.',
    'pallor': 'Mild pallor is present on conjunctiva and palms. Jaundice, cyanosis, clubbing and oedema are absent.',
    'anthropometry': 'Weight 9.4 kg; height 85 cm; MUAC 12.0 cm. Weight-for-age is between -3 and -2 SD, not stunted, and MUAC indicates moderate acute malnutrition.',
    'vitals': 'Pulse 118/min; temperature 100.2 °F; respiratory rate 28/min; capillary refill 2 seconds; BP not routinely recorded below 3 years.',
    'abdomen': 'Abdomen soft and not distended; no tenderness or organomegaly; bowel sounds active.',
    'respiratory': 'No fast breathing or chest indrawing; normal vesicular breath sounds.',
}

LAB_FINDINGS = {
    'hb': ('Haemoglobin 9.2 g/dL', 'Moderate anaemia'),
    'stool': ('Watery stool; no RBC, pus cells, ova or cyst', 'Non-inflammatory watery diarrhoea'),
    'glucose': ('Random blood glucose 88 mg/dL', 'Normal'),
    'malaria': ('Rapid malaria antigen negative', 'Malaria not the cause'),
}

def default_state():
    return {'revealed':[], 'exam':[], 'labs':[], 'asked':[], 'phase':'Interview', 'score':0}

def state_for(session):
    state=session.state or default_state()
    for key, value in default_state().items():
        state.setdefault(key, value)
    return state

@login_required
def simulation_room(request, slug):
    case=get_object_or_404(Case,slug=slug,status='published')
    session,_=SimulationSession.objects.get_or_create(user=request.user,case=case,status='active')
    state=state_for(session)
    if request.method=='POST':
        action=request.POST.get('action','interview')
        if action=='reset':
            session.state=default_state(); session.score=0
            session.completed_at=None; session.status='active'; session.save()
            SimulationMessage.objects.filter(session=session).delete()
            return JsonResponse({'ok':True,'state':session.state})
        if action=='interview':
            message=request.POST.get('message','').strip()
            if not message:
                return JsonResponse({'error':'Please enter a question.'},status=400)
            lower=message.lower()
            reply='The informant says that this detail is not available in the approved case facts. I can answer from Rohan’s history, examination and family/social findings.'
            matched=False
            for keywords,answer in KNOWN_ANSWERS:
                if any(keyword.lower() in lower for keyword in keywords):
                    reply=answer; matched=True
                    state['revealed'] = list(set(state['revealed']+[keywords[0]]))
                    break
            if matched:
                state['score']=min(100,state['score']+3)
            state['phase']='Interview'; session.state=state
            session.score=state['score']; session.save()
            SimulationMessage.objects.create(session=session,role='student',message=message)
            SimulationMessage.objects.create(session=session,role='patient',message=reply,metadata={'revealed':matched})
            return JsonResponse({'reply':reply,'state':state})
        if action=='exam':
            target=request.POST.get('target','').lower()
            finding=None
            for key,value in EXAM_FINDINGS.items():
                if key in target or any(word in target for word in [key]):
                    finding=value; break
            if not finding:
                return JsonResponse({'error':'Choose a listed examination, or no finding is available in this case.'},status=400)
            state['exam']=list(set(state['exam']+[next(k for k,v in EXAM_FINDINGS.items() if v==finding)]))
            state['score']=min(100,state['score']+5); state['phase']='Examination'
            session.state=state; session.score=state['score']; session.save()
            SimulationMessage.objects.create(session=session,role='system',message=finding,metadata={'action':'examination','target':target})
            return JsonResponse({'reply':finding,'state':state})
        if action=='lab':
            lab=request.POST.get('lab','').lower()
            if lab not in LAB_FINDINGS:
                return JsonResponse({'error':'This investigation is not part of the approved case.'},status=400)
            result,interpretation=LAB_FINDINGS[lab]
            state['labs']=list(set(state['labs']+[lab]))
            state['score']=min(100,state['score']+5); state['phase']='Investigations'
            session.state=state; session.score=state['score']; session.save()
            SimulationMessage.objects.create(session=session,role='system',message=f'{result} — {interpretation}',metadata={'action':'lab','lab':lab})
            return JsonResponse({'reply':f'{result}\nInterpretation: {interpretation}','state':state})
        if action=='submit':
            diagnosis=request.POST.get('diagnosis','').strip()
            plan=request.POST.get('plan','').strip()
            required=('some dehydration','moderate acute malnutrition','moderate anaemia','75','zinc','feeding')
            text=f'{diagnosis} {plan}'.lower()
            score=sum(12 for word in required if word in text)
            critical={'hydration': 'some dehydration' in text, 'ors': '75' in text or 'ors' in text,
                      'zinc':'zinc' in text,'feeding':'feed' in text or 'feeding' in text,
                      'no_inappropriate_drugs': 'no antibiotic' in text or 'no antibiotics' in text}
            missed=[name for name,done in critical.items() if not done]
            state['phase']='Debrief'; state['score']=min(100,state['score']+score)
            session.state=state; session.score=state['score']; session.status='completed'; session.completed_at=timezone.now(); session.save()
            feedback='Good clinical reasoning. ' if not missed else 'Review missed critical actions: '+', '.join(missed)+'. '
            feedback+='Plan B ORS is 75 ml/kg over 4 hours; give zinc 20 mg once daily for 14 days; continue feeding and do not give antibiotics or anti-diarrhoeal drugs.'
            SimulationMessage.objects.create(session=session,role='system',message=feedback,metadata={'action':'debrief','missed':missed})
            return JsonResponse({'reply':feedback,'missed':missed,'score':session.score,'state':state})
    messages=SimulationMessage.objects.filter(session=session).order_by('timestamp')
    return render(request,'simulation/room.html',{'case':case,'session':session,'state':state,'messages':messages})

# Create your views here.
