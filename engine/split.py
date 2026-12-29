from engine.extract import extract_pages

def split_pdf(reader, page_groups):
    if not page_groups:
        raise ValueError("Select at least one page group")

    writers = []

    try:
        for group in page_groups:
            writers.append(extract_pages(reader, group))

        return writers

    except Exception:
        for writer in writers:
            writer.close()
        raise