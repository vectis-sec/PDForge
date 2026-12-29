import pypdf


def protect_pdf(reader, password):
    if not password.strip():
        raise ValueError("Password cannot be empty")

    writer = pypdf.PdfWriter(clone_from=reader)

    try:
        writer.encrypt(password, algorithm="AES-256")
        return writer
    except Exception:
        writer.close()
        raise


def remove_password(reader):
    return pypdf.PdfWriter(clone_from=reader)


def change_password(reader, new_password):
    return protect_pdf(reader, new_password)