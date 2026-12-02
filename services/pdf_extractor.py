
import pymupdf


def extract_pdf_text(pdf_path):

    extracted_pages = []

    doc = pymupdf.open(pdf_path)

    try:
        for page_index, page in enumerate(doc):

            page_number = page_index + 1

            text = page.get_text("text", sort=True)

            extracted_pages.append({
                "page_number": page_number,
                "content": text
            })

    finally:
        doc.close()

    return extracted_pages
