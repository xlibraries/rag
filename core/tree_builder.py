import json

def build_tree(sections, llm):
    tree = []

    for sec in sections:
        prompt = f"""
You are a research engineer.

Convert this section into structured JSON:
Return:
{{
"title": "",
"summary": "",
"technical_keywords": [],
"core_equations": []
}}

Section:
{sec["content"][:4000]}
"""

        output = llm.generate(prompt)

        try:
            node_json = output[output.find("{"):output.rfind("}")+1]
            node = json.loads(node_json)
        except Exception:
            node = {
                "title": sec["title"],
                "summary": "Parsing failed",
                "technical_keywords": [],
                "core_equations": []
            }

        tree.append(node)

    return tree