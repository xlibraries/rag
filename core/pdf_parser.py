import fitz  # PyMuPDF

def extract_sections(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = ""

    for page in doc:
        full_text += page.get_text()

    # Simple heuristic split by section numbers
    sections = []
    current = {"title": "Root", "content": ""}

    for line in full_text.split("\n"):
        if line.strip().startswith(tuple(str(i) for i in range(1, 10))):
            if current["content"]:
                sections.append(current)
            current = {"title": line.strip(), "content": ""}
        else:
            current["content"] += line + "\n"

    sections.append(current)
    return sections