# MEDSIM Community Medicine Platform

A bilingual Django/HTMX learning and research prototype for Community Medicine.

## Run locally

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_medsim
python manage.py runserver
```

Open `http://127.0.0.1:8000/login/`.

Demo accounts:
- Administrator: `admin` / `medsim123`
- Student: `student` / `medsim123`

Faculty content management is available at `/admin/`.

## Included
- Responsive navy/teal MEDSIM interface
- English, Hindi and Both case presentation modes
- Case Library search and category filtering with HTMX
- Reusable bilingual case-section data model
- Published Case 001 seed and 18 ordered presentation sections
- B.G. Prasad educational calculator
- Screening sensitivity/specificity calculator
- Source-controlled deterministic virtual-patient MVP
- Django role/profile foundation
- Demo seeding command
- Exact source-DOCX import command
- Interview, examination, investigation and debrief simulation flow

## Import the supplied acute diarrhoea case

```powershell
python manage.py import_case_docx "C:\Users\Lenovo\Downloads\Clinicosocial_Case_Presentation_Acute_Diarrhoea (1).docx"
```

## Case source note
The acute-diarrhoea `.docx` named in the blueprint was not present in the supplied attachments. The project currently contains a traceable blueprint-aligned seed marked for source verification. Import or revise the exact source in Django Admin to replace it; the reusable section engine requires no template redesign.
