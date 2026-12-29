import pypdf

def extract_pages(reader, pages):
    if not pages:
        raise ValueError("Select at least one page")

    total_pages = len(reader.pages)

    for page in pages:
        if type(page) is not int:
            raise ValueError("Page index must be an integer")

        if not 0 <= page < total_pages:
            raise ValueError(f"Invalid page index: {page}")

    writer = pypdf.PdfWriter()

    try:
        for page in pages:
            writer.add_page(reader.pages[page])

        return writer

    except Exception:
        writer.close()
        raise