import json
from core.llm_engine import LLMEngine
from core.pdf_parser import extract_sections
from core.tree_builder import build_tree
from core.tree_search import search_tree

PDF_PATH = "data/pdfs/Aman_Agrawal_Resume.pdf"

def main():
    llm = LLMEngine()

    sections = extract_sections(PDF_PATH)
    tree = build_tree(sections, llm)

    with open("data/trees/Aman_Agrawal_Resume_tree.json", "w") as f:
        json.dump(tree, f, indent=2)

    while True:
        query = input("\nAsk question: ")
        result = search_tree(tree, query, llm)
        print(result)

if __name__ == "__main__":
    main()