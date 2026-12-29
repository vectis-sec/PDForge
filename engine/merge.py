import pypdf


def insert_pdf(base_reader, insert_reader, position):
    if type(position) is not int:
        raise ValueError("Position must be an integer")

    if not 0 <= position <= len(base_reader.pages):
        raise ValueError("Invalid insertion position")

    writer = pypdf.PdfWriter(clone_from=base_reader)

    try:
        writer.merge(position, insert_reader)
        return writer

    except Exception:
        writer.close()
        raise


def merge_pdfs(readers):
    if len(readers) < 2:
        raise ValueError("At least two PDFs are required")

    writer = pypdf.PdfWriter()

    try:
        for reader in readers:
            writer.append(reader)

        return writer

    except Exception:
        writer.close()
        raise