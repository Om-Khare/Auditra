import fitz

def extract_text_from_pdf(pdf_bytes):

    doc = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    print("Pages:", len(doc))

    text = ""

    for i, page in enumerate(doc):
        page_text = page.get_text()

        print(f"Page {i+1} chars:", len(page_text))

        text += page_text

    return text