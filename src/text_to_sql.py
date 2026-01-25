

import ollama

class TextToSQLTranslator:
    """
    Docstring for TextToSQLTranslator
    Converts NL questions into SQL queries
    """
    def __init__(self,model_name = "llama3"):
        self.model = model_name

        #explicit schema definition
        self.schema = """
        Table name: store_data

        store,article,sales,stock_out,month

        Columns:
        - store (string) : Store Identifier
        - article (string) : Product/item Name
        - sales (integer) : Units sold
        - stock_out (integer) : Stock out count
        - month (string) : Month name

        """

    def generate_sql(self, question:str) ->str:
        """
        Docstring for generate_sql
        Generate SQL query from Natural Language question
        """

        #create a prompt
        prompt = f"""

You are expert Data Analyst

Convert the user question to valid SQL query

Rules:
- Use ONLY the table and columns required
- Do NOT hallucinate columns
- Do NOT add explanations
- Return ONLY SQL

Schema:
{self.schema}

Question:
{question}

SQL:

"""
        response = ollama.generate(model = self.model, prompt=prompt)

        sql = response["response"].strip()
        sql = sql.replace("```sql", "").replace("```", "").strip()

        return sql





    

