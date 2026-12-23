
import pypdf
import os


def merge_pdfs():
    writer = pypdf.PdfWriter()
    flag = True
    try:
        while flag:
            pdf1 = input("Enter the first pdf file: ")
            pdf2 = input("Enter the second pdf file: ")
            if(os.path.isfile(pdf1) and os.path.isfile(pdf2)):
               name1, ext1 = os.path.splitext(pdf1)
               name2, ext2 = os.path.splitext(pdf2)
               if (ext1.lower()=='.pdf' and ext2.lower()=='.pdf'):
                   try:
                       reader1 = pypdf.PdfReader(pdf1)
                       reader2 = pypdf.PdfReader(pdf2)

                       # Check both PDFs independently
                       for reader, pdf_path in [(reader1, pdf1), (reader2, pdf2)]:

                            if reader.is_encrypted:

                                while True:
                                    password = input(f"Enter PDF password for {pdf_path}: ")
                                    result = reader.decrypt(password)

                                    if result != 0:
                                        print("PDF unlocked successfully")
                                        break
                                    else:
                                        print("Wrong password. Try again.")
        
                       print("Both PDFs are ready for processing")
                       flag = False
                   except Exception as e:
                       print(e)
               else:
                   print("Error")
            else:
                print("Error")
            
            
        flag = True
        while flag:
            choice = input("Which one you want to insert?\n1. pdf1\n2. pdf2\n\nEnter:")
            if (choice == "1" or choice == "2"):
                flag = False
            else:
                print("Error")
        flag = True
        if (choice == "1"):
            base_pdf = reader2
            insert_pdf = reader1
            
        elif (choice == "2"):
            base_pdf = reader1
            insert_pdf = reader2

        writer.append(base_pdf)
        no_of_pages = len(writer.pages)
            
        while flag:
            posi = input(f"Enter the position you want to merge from 0 to {no_of_pages}: ")
            try:
                posi = int(posi)
            except Exception as e:
                print(e)
                continue
            if posi>=0 and posi<=no_of_pages:
                flag = False
            else:
                print("Invalid Position")
                        
        writer.merge(posi, insert_pdf)
            

        while True:
            output_filename = input("Enter your desired output filename: ").strip()

            if not output_filename:
                print("Filename cannot be empty")
                continue

            if not output_filename.lower().endswith(".pdf"):
                output_filename += ".pdf"

            try:
                with open(output_filename, "xb") as output_file:
                    writer.write(output_file)

                print("PDF successfully saved!")
                break

            except FileExistsError:
                print("File already exists")

            except PermissionError:
                print("Permission denied")

            except OSError as e:
                print(f"Error saving file: {e}")

                
    except (pypdf.errors.PdfReadError, OSError) as e:
        print(f"PDF processing failed: {e}") 

    finally:
        writer.close()
        reader1.close()
        reader2.close()
        

def split_pdf():
    pass

def rotate_pdf():
    pass

def extract_pages():
    pass

def count_pages(pdf):
    reader = pypdf.PdfReader(pdf)
    try:
        return len(reader.pages)
    finally:
        reader.close()

if __name__ == "__main__":
    merge_pdfs()
