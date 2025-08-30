import fitz  # PyMuPDF

def process_pdf(pdf_file):
    pdf_text = ""
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    for page in doc:
        pdf_text += page.get_text()
    return pdf_text
