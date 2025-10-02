from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.conf import settings
from .models import FileConversion
import os
from docx import Document
from PyPDF2 import PdfReader
from fpdf import FPDF, HTMLMixin
from pdf2image import convert_from_path
from PIL import Image, ImageDraw, ImageFont  # Required for rendering text into images
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Update this path if needed

class PDF(FPDF, HTMLMixin):
    """Custom FPDF class to handle Unicode characters."""
    def write_unicode(self, text):
        # Replace unsupported characters with a placeholder
        self.set_font("Arial", size=12)
        self.multi_cell(0, 10, text.encode('latin-1', 'replace').decode('latin-1'))

def index(request):
    if request.method == 'POST' and request.FILES.get('file') and request.POST.get('convert_to'):
        uploaded_file = request.FILES['file']
        convert_to = request.POST['convert_to']

        if uploaded_file.size == 0:
            return render(request, 'converter/index.html', {
                'error': 'The uploaded file is empty.'
            })

        # Ensure the converted/ directory exists
        converted_dir = os.path.join(settings.MEDIA_ROOT, 'converted')
        os.makedirs(converted_dir, exist_ok=True)

        # Save the uploaded file in the database
        conversion = FileConversion.objects.create(
            uploaded_file=uploaded_file,
            convert_to=convert_to
        )
        uploaded_path = conversion.uploaded_file.path

        converted_filename = 'converted_file'
        output_path = None

        try:
            # Word to PDF conversion
            if convert_to == 'pdf' and uploaded_file.name.endswith('.docx'):
                pdf = PDF()
                pdf.add_page()
                doc = Document(uploaded_path)
                for paragraph in doc.paragraphs:
                    pdf.write_unicode(paragraph.text)
                output_path = os.path.join(converted_dir, converted_filename + '.pdf')
                pdf.output(output_path)

            # PDF to Word conversion
            elif convert_to == 'docx' and uploaded_file.name.endswith('.pdf'):
                reader = PdfReader(uploaded_path)
                doc = Document()
                for page in reader.pages:
                    text = page.extract_text()
                    if text:
                        doc.add_paragraph(text)
                output_path = os.path.join(converted_dir, converted_filename + '.docx')
                doc.save(output_path)

            # PDF to Image conversion
            elif convert_to == 'jpg' and uploaded_file.name.endswith('.pdf'):
                poppler_path = r'C:\poppler\bin'  # Update this path if needed
                images = convert_from_path(uploaded_path, poppler_path=poppler_path)
                output_path = os.path.join(converted_dir, converted_filename)
                os.makedirs(output_path, exist_ok=True)
                for i, image in enumerate(images):
                    image.save(os.path.join(output_path, f'page_{i + 1}.jpg'), 'JPEG')

            # Text to PDF conversion
            elif convert_to == 'pdf' and uploaded_file.name.endswith('.txt'):
                pdf = PDF()
                pdf.add_page()
                with open(uploaded_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        pdf.write_unicode(line.strip())
                output_path = os.path.join(converted_dir, converted_filename + '.pdf')
                pdf.output(output_path)

            # Image to Word conversion
            elif convert_to == 'docx' and uploaded_file.name.endswith(('.jpg', '.jpeg', '.png')):
                image = Image.open(uploaded_path)
                text = pytesseract.image_to_string(image)
                doc = Document()
                doc.add_paragraph(text)
                output_path = os.path.join(converted_dir, converted_filename + '.docx')
                doc.save(output_path)

            # Word to Text conversion
            elif convert_to == 'txt' and uploaded_file.name.endswith('.docx'):
                doc = Document(uploaded_path)
                text = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
                output_path = os.path.join(converted_dir, converted_filename + '.txt')
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(text)

            # Word to Image conversion
            elif convert_to == 'jpg' and uploaded_file.name.endswith('.docx'):
                doc = Document(uploaded_path)
                output_path = os.path.join(converted_dir, converted_filename)
                os.makedirs(output_path, exist_ok=True)

                # Render each paragraph as an image
                for i, paragraph in enumerate(doc.paragraphs):
                    if paragraph.text.strip():  # Skip empty paragraphs
                        img = Image.new('RGB', (800, 600), color=(255, 255, 255))
                        draw = ImageDraw.Draw(img)
                        font = ImageFont.load_default()  # Use default font
                        draw.text((10, 10), paragraph.text, fill=(0, 0, 0), font=font)
                        img.save(os.path.join(output_path, f'page_{i + 1}.jpg'))

            # PDF to Text conversion
            elif convert_to == 'txt' and uploaded_file.name.endswith('.pdf'):
                reader = PdfReader(uploaded_path)
                text = ''
                for page in reader.pages:
                    text += page.extract_text() + '\n'
                output_path = os.path.join(converted_dir, converted_filename + '.txt')
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(text)

            else:
                return render(request, 'converter/index.html', {
                    'error': f'Unsupported conversion for file type: {uploaded_file.name.split(".")[-1]} to {convert_to}.'
                })

            # Update the converted file path in the database
            conversion.converted_file.name = os.path.relpath(output_path, settings.MEDIA_ROOT)
            conversion.save()

            # Pass context to result.html
            return render(request, 'converter/result.html', {
                'converted_file': conversion.converted_file.name if convert_to != 'jpg' else output_path,
                'convert_to': convert_to
            })

        except Exception as e:
            return render(request, 'converter/index.html', {
                'error': f'Error during conversion: {e}'
            })

    return render(request, 'converter/index.html')
