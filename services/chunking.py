
def create_chunks(
    extracted_pages,
    extracted_tables=None,
    chunk_size=1000,
    overlap=150
):
    """
    Create text and financial table chunks
    while preserving source page metadata.
    """

    chunks = []

    # Process normal PDF text
    for page in extracted_pages:

        text = page.get("content", "").strip()
        page_number = page.get("page_number")

        if not text:
            continue

        start = 0

        while start < len(text):

            end = min(start + chunk_size, len(text))

            # Prefer splitting at a newline or word boundary
            if end < len(text):
                split_at = text.rfind("\n", start, end)

                if split_at <= start:
                    split_at = text.rfind(" ", start, end)

                if split_at > start:
                    end = split_at

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "content": chunk_text,
                    "page_number": page_number,
                    "content_type": "text"
                })

            if end >= len(text):
                break

            start = max(end - overlap, start + 1)

    # Process financial tables separately
    for table in extracted_tables or []:

        table_content = table.get("content", "").strip()

        if not table_content:
            continue

        chunks.append({
            "content": table_content,
            "page_number": table.get("page_number"),
            "table_number": table.get("table_number"),
            "content_type": "financial_table"
        })

    return chunks
