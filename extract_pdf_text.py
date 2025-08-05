import PyPDF2

def extract_text_from_pdf(file_path):
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for i, page in enumerate(reader.pages):
            print(f"\n--- Page {i+1} ---\n")
            print(page.extract_text())

# Example usage:
extract_text_from_pdf("sample.pdf")  # replace with your actual PDF filename
