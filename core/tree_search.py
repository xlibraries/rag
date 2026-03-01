def search_tree(tree, query, llm):
    prompt = f"""
You are a research engineer.

Given this paper structure:
{tree}

User query:
{query}

Return list of relevant section titles and reason.
"""

    return llm.generate(prompt)