import os
from pdf2image import convert_from_path
import pytesseract
from PIL import Image

# ---------- INPUT ----------
pdf_path = "US7812150.pdf"   # your PDF file
base_output_dir = "Pdf_Data"   # main folder
dpi = 300

# ---------- CREATE FOLDER STRUCTURE ----------
pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
pdf_dir = os.path.join(base_output_dir, pdf_name)
images_dir = os.path.join(pdf_dir, "images")

os.makedirs(images_dir, exist_ok=True)
'''
# ---------- PDF → IMAGES ----------
pages = convert_from_path(pdf_path, dpi=dpi)

print(f"Total pages: {len(pages)}")

for i, page in enumerate(pages):
    image_path = os.path.join(images_dir, f"page_{i+1}.png")
    page.save(image_path, "PNG")'''

#Image creation one page at a time
from pdf2image import pdfinfo_from_path, convert_from_path

# Get total number of pages
info = pdfinfo_from_path(pdf_path)
total_pages = info["Pages"]

print(f"Total pages: {total_pages}")

# Convert one page at a time
for page_num in range(1, total_pages + 1):
    print(f"Converting page {page_num}...")

    page = convert_from_path(
        pdf_path,
        dpi=300,          # Start with 150 DPI
        first_page=page_num,
        last_page=page_num
    )[0]

    image_path = os.path.join(images_dir, f"page_{page_num}.png")
    page.save(image_path, "PNG")

    print(f"Saved page {page_num}")

print("PDF converted to images ✅")

# ---------- OCR ----------
ocr_text_file = os.path.join(pdf_dir, "ocr_text.txt")

with open(ocr_text_file, "w", encoding="utf-8") as f:
    for i in range(1, total_pages + 1):
        img_path = os.path.join(images_dir, f"page_{i}.png")
        img = Image.open(img_path)

        text = pytesseract.image_to_string(
            img,
            config="--oem 3 --psm 4"
        )

        f.write(f"\n\n===== PAGE {i+1} =====\n\n")
        f.write(text)

print("OCR text saved to ocr_text.txt ✅")
# Example: convert PDF pages to images
'''pages = convert_from_path('US20230167446A1.pdf',dpi='300')  # replace with your PDF file path

for i, page in enumerate(pages, start=1):
    page.save(f"page_{i}.png", "PNG")
# Save the first page as a PNG
pages[0].save('page1.png', 'PNG')

#save all pdfimages in a folder
# -------- CONFIG --------
PDF_PATH = "US20230167446A1.pdf"      # your PDF file name
OUTPUT_DIR = "images"       # folder to save images
DPI = 300                   # good for OCR
# ------------------------

# Create images folder if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Convert PDF to images
pages = convert_from_path(PDF_PATH, dpi=DPI)

# Save each page
for i, page in enumerate(pages, start=1):
    image_path = os.path.join(OUTPUT_DIR, f"page_{i}.png")
    page.save(image_path, "PNG")

print(f"✅ {len(pages)} pages saved in '{OUTPUT_DIR}' folder")

# image ocr text etraction
image_folder = "images"        # folder containing PNG images
output_txt = "ocr_output.txt"  # intermediate text file

custom_config = r"--oem 3 --psm 6"

with open(output_txt, "w", encoding="utf-8") as out:
    for file in sorted(os.listdir(image_folder)):
        if file.lower().endswith(".png"):
            img_path = os.path.join(image_folder, file)
            text = pytesseract.image_to_string(
                Image.open(img_path),
                config=custom_config
            )

            out.write(f"\n===== {file} =====\n")
            out.write(text)
            out.write("\n")

print("OCR text saved to ocr_output.txt ✅")'''
