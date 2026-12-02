
import pymupdf


def extract_pdf_tables(pdf_path):

    extracted_tables = []

    doc = pymupdf.open(pdf_path)

    try:
        for page_index, page in enumerate(doc):

            page_number = page_index + 1

            try:
                table_finder = page.find_tables()

                for table_index, table in enumerate(
                    table_finder.tables
                ):

                    table_markdown = table.to_markdown()

                    extracted_tables.append({
                        "page_number": page_number,
                        "table_number": table_index + 1,
                        "content": table_markdown,
                        "type": "financial_table"
                    })

            except Exception as error:
                print(
                    f"Table extraction error on page "
                    f"{page_number}: {error}"
                )

    finally:
        doc.close()

    return extracted_tables
