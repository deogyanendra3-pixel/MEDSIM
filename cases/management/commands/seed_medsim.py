from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from cases.models import Case, CaseSection
from statistics_lab.models import StatisticsTopic

class Command(BaseCommand):
    help='Seed MEDSIM demo data'

    def handle(self,*args,**options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin','admin@medsim.local','medsim123')
        if not User.objects.filter(username='student').exists():
            User.objects.create_user('student','student@medsim.local','medsim123')

        case,_=Case.objects.update_or_create(
            code='CM-CASE-001',
            defaults={
                'title_en':'Acute Watery Diarrhoea with Some Dehydration, Moderate Acute Malnutrition and Anaemia in an Under-Five Child',
                'title_hi':'पांच वर्ष से कम आयु के बच्चे में तीव्र जलीय अतिसार, कुछ निर्जलीकरण, मध्यम तीव्र कुपोषण और रक्ताल्पता',
                'slug':'acute-watery-diarrhoea-under-five',
                'category':'Clinicosocial / family',
                'case_type':'Family and index case study',
                'short_description':'A structured rural family and index-child case for diarrhoea, dehydration, nutrition, anaemia and social assessment.',
                'difficulty':'Intermediate','estimated_minutes':55,'age_group':'Under-five',
                'setting':'Rural field practice area — Ward 3, Rampur village, RHTC field practice area',
                'status':'published','source_document':'Clinicosocial_Case_Presentation_Acute_Diarrhoea.docx',
                'source_version':'Blueprint-aligned seed · source document pending verification',
                'learning_objectives':['Assess dehydration and nutritional status','Present an orderly clinicosocial history','Apply socioeconomic and environmental assessment','Identify family and community prevention actions'],
            })
        case.sections.all().delete()
        sections=[
            ('overview','Case overview','परिचय','The index child is presented as a pseudonymous under-five case. The family is described as a six-member, three-generation agricultural-labour household.','सूचक बच्चे की पहचान छद्म नाम से की गई है। परिवार में छह सदस्य और तीन पीढ़ियाँ हैं।'),
            ('family','A. Family case presentation','पारिवारिक केस प्रस्तुति','Present the household, family composition, occupation, income, housing, water, sanitation, waste management and social environment.','परिवार की संरचना, पेशा, आय, आवास, पेयजल, शौचालय, अपशिष्ट प्रबंधन और सामाजिक वातावरण का वर्णन करें।'),
            ('story','B. Story-style presentation','कथा शैली में प्रस्तुति','Master Rohan, a young child from Rampur, was brought with recent watery diarrhoea and visible compromise of nutrition and health. Present the story chronologically, then complete the structured proforma.','रम्पुर के मास्टर रोहन को हाल के जलीय दस्त और पोषण संबंधी जोखिम के साथ चिकित्सा सुविधा लाया गया। स्थिति को क्रमवार प्रस्तुत करें।'),
            ('identification','1. Identification details','पहचान विवरण','Record the child’s pseudonym, age, sex, address, informant, date of examination and appropriate identification information.','बच्चे का छद्म नाम, आयु, लिंग, पता, सूचनाकर्ता, परीक्षा की तिथि और पहचान संबंधी विवरण दर्ज करें।'),
            ('complaints','2. Presenting complaints','मुख्य शिकायतें','Document watery stools, frequency, duration, vomiting if present, thirst, reduced intake, weakness and other reported complaints in chronological order.','जलीय मल, मल की आवृत्ति, अवधि, उल्टी, प्यास, कम भोजन, कमजोरी और अन्य शिकायतों को क्रमवार दर्ज करें।'),
            ('history','3. History of presenting complaints','वर्तमान रोग का इतिहास','Obtain onset, progression, stool character, dehydration signs, fever, urine output, feeding during illness and possible exposure or contamination.','रोग की शुरुआत, प्रगति, मल का स्वरूप, निर्जलीकरण के संकेत, बुखार, मूत्रत्याग, बीमारी में भोजन और संभावित प्रदूषण पूछें।'),
            ('treatment','4. Treatment history','उपचार का इतिहास','Record prior home care, oral rehydration, medicines, traditional remedies, facility visits and response to earlier treatment.','घरेलू देखभाल, ओआरएस, दवाएँ, पारंपरिक उपचार, सुविधा पर यात्रा और पहले उपचार की प्रतिक्रिया दर्ज करें।'),
            ('child-history','5. Child-specific history','बच्चे से संबंधित इतिहास','Include antenatal, natal and neonatal history, immunisation, growth and developmental milestones, feeding and relevant birth information.','गर्भावस्था, जन्म और नवजात इतिहास, टीकाकरण, वृद्धि-विकास के मील के पत्थर और संबंधित जन्म जानकारी शामिल करें।'),
            ('past-history','6. Past history','पूर्व रोग इतिहास','Ask about previous diarrhoeal episodes, hospitalisation, chronic illness, surgery, allergies and recurrent infections.','पूर्व दस्त के प्रकरण, अस्पताल में भर्ती, पुरानी बीमारी, शल्यक्रिया, एलर्जी और बार-बार होने वाले संक्रमण पूछें।'),
            ('personal','7. Personal history','व्यक्तिगत इतिहास','Relevant child and caregiver habits, sleep, bowel and bladder pattern, diet routine and behavioural observations should be recorded.','बच्चे और देखभालकर्ता की प्रासंगिक आदतें, नींद, मल-मूत्र की प्रवृत्ति, आहार और व्यवहार संबंधी टिप्पणियाँ दर्ज करें।'),
            ('nutrition','8. Nutritional history','पोषण इतिहास','Obtain breastfeeding/complementary feeding, 24-hour dietary recall, meal frequency, dietary diversity, appetite and anthropometric assessment.','स्तनपान/पूरक आहार, 24 घंटे का आहार स्मरण, भोजन की आवृत्ति, आहार विविधता, भूख और एंथ्रोपोमेट्रिक मूल्यांकन लें।'),
            ('family-history','9. Family composition and history','पारिवारिक संरचना और इतिहास','Document a family composition table, family tree, intergenerational occupation and relevant hereditary or infectious disease history.','पारिवारिक संरचना तालिका, परिवार वृक्ष, पीढ़ियों के पेशे और संबंधित वंशागत या संक्रामक रोग इतिहास दर्ज करें।'),
            ('psychosocial','10. Psychosocial history','मनो-सामाजिक इतिहास','Explore the illness impact on sleep, schooling, play, caregiver stress, household workload and family coping.','बीमारी का नींद, स्कूल, खेल, देखभालकर्ता के तनाव, घरेलू कार्यभार और परिवार की सामना करने की क्षमता पर प्रभाव पूछें।'),
            ('ses','11. Socioeconomic history','सामाजिक-आर्थिक इतिहास','Use the modified B.G. Prasad or institutional SES tool with the current verified CPI-IW reference month. Record source, effective date and approval.','संशोधित बी. जी. प्रसाद या संस्थागत सामाजिक-आर्थिक मापनी का उपयोग करें। CPI-IW का सत्यापित संदर्भ माह, तिथि और अनुमोदन दर्ज करें।'),
            ('environment','12. Housing and environment','आवास और पर्यावरण','Assess overcrowding, ventilation, lighting, kitchen fuel and location, drinking-water source/treatment, latrine, wastewater and solid-waste management.','भीड़भाड़, वेंटिलेशन, रोशनी, रसोई ईंधन/स्थान, पेयजल स्रोत/उपचार, शौचालय, अपशिष्ट जल और कचरा प्रबंधन का मूल्यांकन करें।'),
            ('kap','Knowledge, attitude and practices','ज्ञान, अभिवृत्ति और व्यवहार','Assess diarrhoea danger-sign knowledge, ORS/home-fluid practice, handwashing, safe water, feeding during illness and care-seeking attitude.','दस्त के खतरे के संकेत, ओआरएस/घरेलू तरल अभ्यास, हाथ धोना, सुरक्षित पानी, बीमारी में भोजन और देखभाल प्राप्त करने की अभिवृत्ति का मूल्यांकन करें।'),
            ('clinical','Clinical assessment','नैदानिक मूल्यांकन','Assess general condition, consciousness, hydration, skin pinch, pulses, respiratory pattern, nutritional anthropometry, pallor and relevant systemic findings.','सामान्य स्थिति, चेतना, निर्जलीकरण, त्वचा की पकड़, नाड़ी, श्वसन, एंथ्रोपोमेट्री, पीलापन और अन्य प्रणालीगत निष्कर्ष देखें।'),
            ('summary','Summary and community implications','सारांश और सामुदायिक महत्व','Summarise the case, diagnosis, differential priorities, management, prevention, family counselling and referral or follow-up plan.','केस का सार, निदान, विभेदक प्राथमिकताएँ, प्रबंधन, रोकथाम, परिवार परामर्श और रेफरल/अनुवर्ती योजना लिखें।'),
        ]
        for index,(key,en,hi,content_en,content_hi) in enumerate(sections):
            CaseSection.objects.create(case=case,order=index+1,section_key=key,heading_en=en,heading_hi=hi,content_en=content_en,content_hi=content_hi)

        topics=[
            ('mean','Mean','माध्य','The arithmetic mean is the sum of observations divided by the number of observations.','पर्यवेक्षणों का योग पर्यवेक्षणों की संख्या से भाग देने पर प्राप्त होता है।','Σx/n','Interval/ratio data, representative observations'),
            ('prasad','B.G. Prasad Classification','बी. जी. प्रसाद वर्गीकरण','Per-capita monthly income is classified using a dated CPI-IW reference table.','प्रति व्यक्ति मास monthly आय का वर्गीकरण CPI-IW संदर्भ तालिका से करें।','Per-capita income = family income / family members','Use verified effective date and approved CPI-IW factor'),
            ('screening','Screening Validity','स्क्रीनिंग वैधता','Sensitivity and specificity describe how a test identifies disease and non-disease states.','संवेदनशीलता एवं विशिष्टता परीक्षण की रोग पहचान क्षमता बताते हैं।','TP/(TP+FN); TN/(TN+FP)','Requires reference standard and complete 2×2 table'),
            ('epidemiology','Incidence and Prevalence','दर और प्रसार','Incidence measures new events; prevalence measures existing and new cases at a defined time.','नवीन घटनाएँ दर से और परिभाषित समय में सभी प्रकरण प्रसार से मापे जाते हैं।','Incidence = new cases/person-time','Define population, period and case criteria'),
            ('sample-size','Sample Size','प्रतिदर्श आकार','A basic sample-size estimate depends on desired precision, variance and study design.','प्रतिदर्श आकार वांछित परिशुद्धता, भिन्नता और अध्ययन डिजाइन पर निर्भर करता है।','n = z²pq/d²','Educational estimate; consult a statistician for design'),
        ]
        for slug,en,hi,ce,ch,f,a in topics:
            StatisticsTopic.objects.update_or_create(slug=slug,defaults={'title_en':en,'title_hi':hi,'concept_en':ce,'concept_hi':ch,'formula':f,'assumptions':a,'report_text':'Report the method, units, source, assumptions and interpretation clearly.'})

        self.stdout.write(self.style.SUCCESS('MEDSIM demo data seeded. Admin: admin / medsim123'))
