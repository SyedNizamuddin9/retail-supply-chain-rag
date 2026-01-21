

import ollama


class LLMAnswerGenerator:#encapuslates configs like model in init & generation logic
    def __init__(self,model_name = "llama3"):#config the model as attribute
        self.model = model_name

    def generate_answer(self, question, retrieved_docs):
        context = "\n".join(retrieved_docs)#join all retr docs in a string, this is a text context block

        prompt = f"""
You are a retail supply chain assistant.

Use ONLY the information provided below to answer the question.
If the answer is not present, say "Not available in the data".


When multiple rows refer to the same article, aggregate them.
List each article only once with total stock-out events.

Context:
{context}

Question:
{question}

Answer:
"""
        response = ollama.generate(model = self.model, prompt = prompt)

        return response["response"]

        


