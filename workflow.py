
import pypdf
import os
import tempfile
from getpass import getpass

def confirm_action(prompt="Do you want to continue?(y/n): "):
    '''Ask the user for confirmation before performing an action, especially
one that modifies the original PDF'''
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("y", "yes"):
            return True
        elif choice in ("n", "no"):
            return False
        else:
            print("Please enter yes or no")

def get_page_number(reader, prompt="Enter page number"):
    '''Allow the user to select a single valid page from a PDF'''
    total_pages = len(reader.pages)
    if total_pages == 0:
        raise ValueError("PDF contains no pages")
    page = get_valid_integer(f"{prompt} (1 to {total_pages}): ", 1, total_pages)
    return page - 1

def get_page_range(reader):
    '''Select a continuous range of pages from a PDF'''
    total_pages = len(reader.pages)
    if total_pages == 0:
        raise ValueError("PDF contains no pages")
    start = get_valid_integer(f"Enter starting page (1 to {total_pages}): ",
                              1, total_pages)
    end = get_valid_integer(f"Enter ending page ({start} to {total_pages}): ",
                            start, total_pages)
    return start - 1, end

def get_page_selection(reader, parameter = False):
    '''Allows users to select arbitrary pages and page ranges simultane
ously'''
    total_pages = len(reader.pages)
    if total_pages == 0:
        raise ValueError("PDF contains no pages")
    while True:
        selection = input(f"Select pages from 1 to {total_pages} "
                          "(e.g. 1,2,3-7,8,10): ")
        selected_pages = []
        collective = []
        try:
            parts = selection.split(",")
            for part in parts:
                part = part.strip()
                if "-" in part:
                    start, end = part.split("-")
                    start = int(start)
                    end = int(end)
                    if not 1 <= start <= end <= total_pages:
                        raise ValueError("Invalid page range")
                    for page in range(start, end + 1):
                        if parameter:
                            collective.append(page - 1)
                        else:
                            selected_pages.append(page - 1)

                    if collective:
                        selected_pages.append(collective)
                        collective = []
                else:
                    page = int(part)
                    if not 1 <= page <= total_pages:
                        raise ValueError("Invalid page number")
                    if parameter:
                        selected_pages.append([page - 1])
                    else:
                        selected_pages.append(page - 1)
                
            if not parameter:
                return list(dict.fromkeys(selected_pages))
            else:
                return selected_pages
        except ValueError as e:
            print(f"Invalid selection: {e}")

def get_output_directory():
    while True:
        directory = input("Enter output directory (press Enter for current directory): ").strip()
        if not directory:
            directory = os.getcwd()

        directory = os.path.abspath(directory)
        if os.path.isdir(directory):
            return directory
        else:
            print("Directory does not exist")

def replace_pdf_writer(writer, pdf_path, expected_pages, password=None):
    pdf_path = os.path.abspath(pdf_path)
    directory = os.path.dirname(pdf_path)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            suffix=".pdf",
            dir=directory,
            delete=False
        ) as temp_file:

            temp_path = temp_file.name
            writer.write(temp_file)

        # Verification starts here
        verify_reader = pypdf.PdfReader(temp_path)

        try:
            if password is not None:
                if not verify_reader.is_encrypted:
                    raise ValueError("PDF encryption failed")
                result = verify_reader.decrypt(password)
                if result == 0:
                    raise ValueError("Password verification failed")
            elif verify_reader.is_encrypted:
                raise ValueError("Unexpected PDF encryption")
            if len(verify_reader.pages) != expected_pages:
                raise ValueError("Page count mismatch")
            print("PDF verification successful!")

        finally:
            verify_reader.close()
        # Replace only after successful verification
        os.replace(temp_path, pdf_path)
        print("Original PDF updated successfully!")
        return pdf_path

    finally:
        if temp_path is not None:
            try:
                os.remove(temp_path)
            except FileNotFoundError:
                pass
            except OSError as e:
                print(f"Temporary file cleanup failed: {e}")

def get_unlocked_pdf(prompt = "Enter the pdf file: ", return_path = False):
    while True:
        pdf = input(prompt).strip()
        if (os.path.isfile(pdf)):
            name, ext = os.path.splitext(pdf)
            if(ext.lower() == '.pdf'):
                reader = None
                try:
                    reader = pypdf.PdfReader(pdf)
                    if reader.is_encrypted:
                        while True:
                            password = getpass(f"Enter PDF password for {pdf}: ")
                            result = reader.decrypt(password)
                            if result != 0:
                                print(f"PDF unlocked successfully... Pages = {len(reader.pages)}")
                                if return_path:
                                    return reader, pdf
                                return reader
                            else:
                                print("Wrong password. Try again")
                    else:
                        print(f"PDF opened successfully... Pages = {len(reader.pages)}")
                        if return_path:
                            return reader, pdf
                        return reader
                except Exception as e:
                    print(f"Error opening PDF: {e}")

                    if reader is not None:
                        reader.close()
            else:
                print("Error")
        else:
            print("Error")

def save_pdf_writer(writer):
    while True:
        output_filename = input("Enter your desired output filename: ").strip()

        if not output_filename:
            print("Filename cannot be empty")
            continue

        if not output_filename.lower().endswith(".pdf"):
            output_filename += ".pdf"

        file_created = False

        try:
            with open(output_filename, "xb") as output_file:
                file_created = True
                writer.write(output_file)

            print("PDF successfully saved!")
            return output_filename

        except Exception as e:
            print(f"Error saving PDF: {e}")

            if file_created:
                try:
                    os.remove(output_filename)
                    print("Incomplete PDF deleted successfully")

                except OSError as cleanup_error:
                    print(f"Cleanup failed: {cleanup_error}")

            if not isinstance(e, OSError):
                raise
        
def get_valid_integer(prompt, minimum, maximum):
    while True:
        posi = input(prompt)
        try:
            posi = int(posi)
        except ValueError:
            print("Please enter a valid integer")
            continue
        if minimum <= posi <= maximum:
            return posi
        else:
            print("Invalid Position")

def get_password():
    while True:
        password = getpass("Enter new password: ")

        if not password.strip():
            print("Password cannot be empty")
            continue

        confirm = getpass("Confirm your password: ")

        if password == confirm:
            return password

        print("Passwords do not match. Try again.")
    
def password_protect_pdf():
    reader, pdf = get_unlocked_pdf(return_path=True)
    writer = None

    try:
        writer = pypdf.PdfWriter(clone_from = reader)
        password = get_password()
        writer.encrypt(password, algorithm = "AES-256")
        replace_pdf_writer(writer, pdf, len(reader.pages), password)

    except Exception as e:
        print(f"Encryption failed: {e}")

    finally:
        if writer is not None:
            writer.close()

        reader.close()

def remove_password_pdf():
    reader, pdf = get_unlocked_pdf(return_path=True)
    writer = None

    try:
        writer = pypdf.PdfWriter(clone_from=reader)
        replace_pdf_writer(writer, pdf, len(reader.pages))

    except Exception as e:
        print(f"Decryption failed: {e}")

    finally:
        if writer is not None:
            writer.close()

        reader.close()

def change_pdf_password():
    reader, pdf = get_unlocked_pdf(return_path=True)
    writer = None

    try:
        writer = pypdf.PdfWriter(clone_from=reader)
        password = get_password()
        writer.encrypt(password, algorithm="AES-256")
        replace_pdf_writer(writer, pdf, len(reader.pages), password)

    except Exception as e:
        print(f"Password change failed: {e}")

    finally:
        if writer is not None:
            writer.close()

        reader.close()

def get_multiple_pdfs(n):
    pdf_files = []
    pdf_paths = []
    try:
        for i in range(n):
            pdf_file, pdf_path = get_unlocked_pdf(return_path = True)
            pdf_files.append(pdf_file)
            pdf_paths.append(pdf_path)

        return pdf_files, pdf_paths
    except BaseException:
        for reader in pdf_files:
            reader.close()
        raise

def customize_merging_order(pdf_readers, pdf_paths):
    new_order = [None] * len(pdf_paths)
    print(f"The Current Order: ")
    for i in range(len(pdf_paths)):
        filename = os.path.basename(pdf_paths[i])
        print(f"{i}\t-->\t{filename}")

    while True:
        for i in range(len(pdf_paths)):
            while True:
                n = get_valid_integer(f"Enter new position for {os.path.basename(pdf_paths[i])} from 0 to {len(pdf_paths)-1}", 0, len(pdf_paths)-1)
                if new_order[n] is None:
                    new_order[n] = pdf_readers[i]
                    break
                else:
                    print("Position already occupied")
        print(f"The Final Order is: ")
        for i in range(len(pdf_paths)):
            print(f"{i}\t-->\t{filename}")
        choice = get_valid_integer(f"Are you sure you want to keep this order?\n1. yes\n2. no\n\nEnter choice: ", 1, 2)
        if choice == 1:
            break
        else:
            new_order = [None] * len(pdf_paths)
                       
    return new_order

def merge_pdfs():
    n = get_valid_integer("How many pdfs you want to merge? ", 2, 30)
    if n==2:
        writer = pypdf.PdfWriter()
        reader1 = None
        reader2 = None
        try:        
            reader1 = get_unlocked_pdf("Enter first pdf")
            reader2 = get_unlocked_pdf("Enter second pdf")
            choice = get_valid_integer("Which one you want to insert?\n1. pdf1\n2. pdf2\n\nEnter:", 1, 2)
            if (choice == 1):
                base_pdf = reader2
                insert_pdf = reader1
                
            elif (choice == 2):
                base_pdf = reader1
                insert_pdf = reader2

            writer.append(base_pdf)
            no_of_pages = len(writer.pages)
                
            posi = get_valid_integer(f"Enter the position you want to merge from {0} to {no_of_pages}: ", 0, no_of_pages)
                            
            writer.merge(posi, insert_pdf)
            save_pdf_writer(writer)
                    
        except (pypdf.errors.PdfReadError, OSError) as e:
            print(f"PDF processing failed: {e}") 

        finally:
            writer.close()

            if reader1 is not None:
                reader1.close()

            if reader2 is not None:
                reader2.close()
    else:
        writer = pypdf.PdfWriter()
        multiple_pdfs = []
        try:
            multiple_pdfs, pdf_paths = get_multiple_pdfs(n)
            choice = get_valid_integer(
                "1. Default order\n"
                "2. Custom order\n\n"
                "Enter choice: ", 1, 2)
            if choice == 2:
                ordered_pdfs = customize_merging_order(multiple_pdfs, pdf_paths)
            else:
                ordered_pdfs = multiple_pdfs
            for reader in ordered_pdfs:
                writer.append(reader)
            save_pdf_writer(writer)

        except Exception as e:
            print(f"PDF merging failed: {e}")

        finally:
            for reader in multiple_pdfs:
                reader.close()

            writer.close()

def split_pdf(reader):
    print("1. Split into individual pages\n2. Split at a specific position\n3. Split every N pages\n4. Split according to custom pages\n")
    choice = get_valid_integer("Enter choice: ", 1, 4)
    if len(reader.pages) == 0:
        raise ValueError("PDF contains no pages")
    writer = pypdf.PdfWriter()
    if choice == 1:
        for i in range(len(reader.pages)):
            writer.add_page(reader.pages[i])
            save_pdf_writer(writer)
            writer.close()
            writer = pypdf.PdfWriter()
        writer.close()

    elif choice == 2:
        posi = get_page_number(reader)
        for i in range(0, posi+1):
            writer.add_page(reader.pages[i])
        save_pdf_writer(writer)
        writer.close()
        writer = pypdf.PdfWriter()
        if not (posi == len(reader.pages)-1):
            for i in range(posi+1, len(reader.pages)):
                writer.add_page(reader.pages[i])
            save_pdf_writer(writer)
            writer.close()

    elif choice == 3:
        n = get_valid_integer("Enter the value of N: ", 1, len(reader.pages))
        remaining = len(reader.pages)
        start = 0
        end = n
        while end<=len(reader.pages):
            for i in range(start, end):
                writer.add_page(reader.pages[i])
            save_pdf_writer(writer)
            writer.close()
            writer = pypdf.PdfWriter()
            start += n
            end += n
            remaining -= n
        if remaining != 0:
            end = start + remaining
            for i in range(start, end):
                writer.add_page(reader.pages[i])
            save_pdf_writer(writer)
        writer.close()

    elif choice == 4:
        selected_pages = get_page_selection(reader, parameter = True)
        for pages in selected_pages:
            for page in pages:
                writer.add_page(reader.pages[page])
            save_pdf_writer(writer)
            writer.close()
            writer = pypdf.PdfWriter()
        if writer != None:
            writer.close()

                
def rotate_pdf(reader):
    writer = pypdf.PdfWriter(clone_from = reader)
    try:
        print("1. Rotate selected pages individually\n2. Rotate entire pdf\n")
        choice = get_valid_integer("Enter the choice: ", 1, 2)
        if choice == 1:
            selected_pages = get_page_selection(reader)
            for page in selected_pages:
                original_rotation = writer.pages[page].rotation
                print(f"Currently modifying page {page + 1}")
                while True:
                    print(f"Current rotation: {writer.pages[page].rotation % 360} degrees")
                    choice = get_valid_integer("1. Back to original\n2. Clockwise\n3. Upside down\n4. Anticlockwise\n5. exit", 1, 5)
                    if choice == 1:
                        writer.pages[page].rotation = original_rotation
                    elif choice == 2:
                        writer.pages[page].rotate(90)
                    elif choice == 3:
                        writer.pages[page].rotate(180)
                    elif choice == 4:
                        writer.pages[page].rotate(270)
                    elif choice == 5:
                        break
                        
        elif choice == 2:
            angle = 0
            while True:
                choice = get_valid_integer("1. Back to original\n2. Clockwise\n3. Upside down\n4. Anticlockwise\n5. exit", 1, 5)
                angle %= 360
                print(f"Current rotation angle: {angle} degrees")
                if choice == 1:
                    angle = 0
                elif choice == 2:
                    angle += 90
                elif choice == 3:
                    angle += 180
                elif choice == 4:
                    angle += 270
                elif choice == 5:
                    break
            for page in writer.pages:
                #original_copy = page
                page.rotate(angle)

        save_pdf_writer(writer)
    except Exception as e:
        print(e)
    finally:
        writer.close()
        
def extract_pages(reader):
    writer = pypdf.PdfWriter()
    print("1. Extract a single page\n2. Extract a continuous range\n3. Extract custom pages\n4. Extract odd pages\n5. Extract even pages")
    choice = get_valid_integer("Enter choice: ", 1, 5)
    if choice == 1:
        posi = get_page_number(reader)
        writer.add_page(reader.pages[posi])
    elif choice == 2:
        start, end = get_page_range(reader)
        for i in range(start, end):
            writer.add_page(reader.pages[i])
    elif choice == 3:
        pages = get_page_selection(reader)
        for i in pages:
            writer.add_page(reader.pages[i])
    elif choice == 4:
        for i in range(len(reader.pages)):
            if (i + 1) % 2 == 0:
                continue
            writer.add_page(reader.pages[i])
    elif choice ==5:
        for i in range(len(reader.pages)):
            if (i + 1) % 2 != 0:
                continue
            writer.add_page(reader.pages[i])
    if len(writer.pages) == 0:
        raise ValueError("No pages match your selection")
    return writer
    

def count_pages(reader):
    return len(reader.pages)

def cli_menu():
    while True:
        print("================================\n\t\t\tPDForge\n================================\n")
        print("1. Merge PDFs\n2. Split PDF\n3. Extract Pages\n4. Rotate PDF\n5. Protect PDF\n6. Remove Password\n7. Change Password\n8. Exit\n")
        print("================================\n")
        print("Enter your choice: ")

        choice = get_valid_integer("Enter your choice: ", 1, 8)
        try:
            if(choice == 1):
                merge_pdfs()
            elif (choice == 2):
                reader = get_unlocked_pdf()
                try:
                    split_pdf(reader)
                finally:
                    reader.close()
            elif (choice == 3):
                reader = get_unlocked_pdf()
                writer = None
                try:
                    writer = extract_pages(reader)
                    save_pdf_writer(writer)
                finally:
                    if writer is not None:
                        writer.close()
                    reader.close()
            elif (choice == 4):
                reader = get_unlocked_pdf()
                try:
                    rotate_pdf(reader)
                finally:
                    reader.close()
            elif (choice == 5):
                password_protect_pdf()
            elif (choice == 6):
                remove_password_pdf()
            elif (choice == 7):
                change_pdf_password()
            else:
                print("Now exiting")
                return
        except Exception as e:
            print(f"Operation failed: {e}")
        

if __name__ == "__main__":
    cli_menu()
