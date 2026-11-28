from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from cases.models import Case, CaseSection


class Command(BaseCommand):
    help = 'Import the authoritative acute diarrhoea DOCX case'

    def add_arguments(self, parser):
        parser.add_argument('path')

    def handle(self, *args, **options):
        path = Path(options['path'])
        if not path.exists():
            raise CommandError(f'DOCX not found: {path}')

        document = Document(str(path))
        title = 'Acute Watery Diarrhoea with Some Dehydration, Moderate Acute Malnutrition and Anaemia in an Under-Five Child'
        owner = User.objects.filter(is_superuser=True).first()
        case, _ = Case.objects.update_or_create(
            code='CM-CASE-001',
            defaults={
                'title_en': title,
                'title_hi': '',
                'slug': 'acute-watery-diarrhoea-under-five',
                'category': 'Clinicosocial / family',
                'case_type': 'Family and index case study',
                'short_description': 'A fictional rural clinicosocial case of acute watery diarrhoea with dehydration, moderate acute malnutrition and anaemia in an under-five child.',
                'difficulty': 'Advanced',
                'estimated_minutes': 75,
                'age_group': 'Under-five',
                'setting': 'Rural field practice area',
                'status': 'published',
                'source_document': path.name,
                'source_version': 'September 2026 source case',
                'learning_objectives': [
                    'Present a complete clinicosocial case in chronological order.',
                    'Assess dehydration, malnutrition and anaemia.',
                    'Calculate socioeconomic status and environmental risk.',
                    'Plan individual, family and community interventions.',
                ],
                'created_by': owner,
            },
        )

        body = []
        current_heading = 'Case overview'
        current_paragraphs = []
        current_tables = []
        def is_heading(text):
            if not text:
                return False
            numbered_headings = (
                '1. Identification details','2. Presenting complaints','3. History of presenting complaints',
                '4. Treatment history','5. Case-specific relevant history','6. Past history','7. Personal history',
                '8. Nutritional history','9. Family composition and history','10. Psychosocial history',
                '11. Socioeconomic history','12. Housing and environment','13. Knowledge, attitude and practices',
                '14. Health facilities and their utilisation',
                '15. Awareness about relevant health programmes and schemes and their utilisation',
                '16. Physical examination','17. Investigations','18. Diagnosis (medical)','19. Summary',
                '20. Management and recommendations','21. Common questions: clinicosocial case viva (with answers for this case)',
            )
            return (
                text.startswith(('A. ', 'B. ', 'Table 17.', 'Figure 17.', 'Appendix '))
                or text in numbered_headings or text in ('Case snapshot',)
            )

        for element in document.element.body:
            tag = element.tag.rsplit('}', 1)[-1]
            if tag == 'p':
                paragraph = Paragraph(element, document)
                text = paragraph.text.strip()
                if not text:
                    continue
                if is_heading(text):
                    if current_paragraphs or current_tables:
                        body.append((current_heading, '\n'.join(current_paragraphs), current_tables))
                    current_heading = text
                    current_paragraphs = []
                    current_tables = []
                else:
                    current_paragraphs.append(text)
            elif tag == 'tbl':
                table = Table(element, document)
                rows = [[cell.text.strip().replace('\n', ' / ') for cell in row.cells] for row in table.rows]
                if rows:
                    current_tables.append(rows)

        if current_paragraphs or current_tables:
            body.append((current_heading, '\n'.join(current_paragraphs), current_tables))

        case.sections.all().delete()
        for order, (heading, content, tables) in enumerate(body, start=1):
            key = f'section-{order}'
            CaseSection.objects.create(
                case=case,
                order=order,
                section_key=key,
                heading_en=heading,
                heading_hi='',
                content_en=content,
                content_hi='',
                content_type='table' if tables else 'text',
                table_data=tables,
            )

        self.stdout.write(self.style.SUCCESS(
            f'Imported {case.code} with {case.sections.count()} source-ordered sections and {len(document.tables)} tables.'
        ))
