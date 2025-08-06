import pdfplumber
import re

def extract_text_from_pdf(pdf_path):
    """
    Extracts all text from a PDF file.
    Returns a single large string containing the document's full text.
    """
    full_text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                full_text += page_text + "\n"
    return full_text


def chunk_into_clauses(text):
    """
    Splits the full document text into numbered clauses.
    Clause numbers may look like: 1.1, 2.2.3 etc.
    Returns a list of clause strings.
    """
    # This regex finds numbered sections followed by text,
    # stopping at the next numbered section or the end.
    pattern = r'(\d+(\.\d+)*\s+.+?)(?=\n\d+(\.\d+)*\s+|$)'
    
    matches = re.findall(pattern, text)
    clauses = [match[0].strip() for match in matches]

    return clauses


# ✅ Testing it standalone
if __name__ == "__main__":
    file_path = "sample_policy.pdf"  # 🔁 Replace with your PDF
    raw_text = extract_text_from_pdf(file_path)

    print("\n🔹 First 5 lines of raw text:\n")
    print("\n".join(raw_text.splitlines()[:5]))  # Preview first lines

    clauses = chunk_into_clauses(raw_text)
    
    print("\n✅ Extracted Clauses:\n")
    for i, clause in enumerate(clauses[:5], 1):
        print(f"[Clause {i}]: {clause}\n")
