import pypdf
from io import BytesIO

def count_pages(reader):
    '''Return the total number of pages in a PDF.'''
    return len(reader.pages)

def is_valid_page(reader, page):
    return type(page) is int and 0 <= page < len(reader.pages)

def unlock_pdf(reader, password=None):
    if not reader.is_encrypted:
        return reader

    if password is None:
        raise ValueError("Password is required")

    result = reader.decrypt(password)

    if result == 0:
        raise ValueError("Incorrect PDF password")

    return reader

def writer_to_bytes(writer):
    with BytesIO() as buffer:
        writer.write(buffer)
        return buffer.getvalue()