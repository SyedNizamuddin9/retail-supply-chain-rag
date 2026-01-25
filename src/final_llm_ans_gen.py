

import ollama

class HybridLLMAnswerGenerator:
    """
    Combines RAG + SQL outputs into a final natural language answer
    """

    def __init__(self, model_name="llama3"):
        self.model = model_name

    def generate_answer(self, question: str, output: dict) -> str:
        route_type = output.get("route_type")
        rag_result = output.get("rag_result")
        sql_result = output.get("sql_result")

        prompt = f"""
You are a senior retail data analyst.

User Question:
{question}

Routing Type:
{route_type}

Retrieved Context (RAG):
{rag_result}

Structured Data Result (SQL):
{sql_result}

Task:
- Combine the above information
- Give a clear, concise business answer
- Do NOT mention RAG or SQL
- Answer in plain English
"""

        response = ollama.generate(
            model=self.model,
            prompt=prompt
        )

        return response["response"].strip()
