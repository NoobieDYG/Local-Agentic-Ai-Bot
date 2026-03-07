import pytesseract
from pdf2image import convert_from_path
from PIL import ImageFilter
import re
import os
# Set path if not in PATH

current_dir = os.getcwd()

# Join the path to tesseract.exe and poppler-25.12.0
#pytesseract.pytesseract.tesseract_cmd = os.path.join(current_dir, 'Program Files', 'Tesseract-OCR', 'tesseract.exe')
#POPPLER_PATH = os.path.join(current_dir, 'poppler', 'poppler-25.12.0', 'Library','bin')

def clean_text(text):

    text = re.sub(r'\s+', ' ', text)


    text = re.sub(r'\b[a-zA-Z]{1,2}\b', '', text)
    text = re.sub(r'[\u0600-\u06FF]+', '', text)

    text = ''.join(ch for ch in text if ch.isprintable())

    text = re.sub(r'[^\w\s\u0600-\u06FF.,:;!?()\-\[\]]+', ' ', text)

    return text.strip()

def extract_text_from_pdf(path):
    images = convert_from_path(
        path,
        dpi=300,
    )

    pages = []

    for i, img in enumerate(images):
        img=img.convert("L")
        img=img.filter(ImageFilter.SHARPEN)
        text = pytesseract.image_to_string(
            img,
            lang="ara+eng",
            config="--oem 3 --psm 4"
        )
        text = clean_text(text)
        pages.append({
            "page": i + 1,
            "text": text
        })

    return pages
