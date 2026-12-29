import pypdf

def rotate_pdf(reader, pages, angle):
    if not pages:
        raise ValueError("Select at least one page")

    if type(angle) is not int or angle % 90 != 0:
        raise ValueError("Invalid rotation angle")

    total_pages = len(reader.pages)

    for page in pages:
        if type(page) is not int or not 0 <= page < total_pages:
            raise ValueError(f"Invalid page index: {page}")

    angle %= 360

    writer = pypdf.PdfWriter(clone_from=reader)

    try:
        for page in dict.fromkeys(pages):
            writer.pages[page].rotate(angle)

        return writer

    except Exception:
        writer.close()
        raise