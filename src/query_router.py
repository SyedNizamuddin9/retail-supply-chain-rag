

class QueryRouter:

    def __init__(self):
        self.sql_keywords = [
            "total", "sum", "count", "highest", "lowest","top", 
            "most", "least", "average", "avg"]

        self.rag_keywords = ["why", "reason", "explain", "issue", "problem"]


    def route_query(self, question:str):
        question_lower = question.lower() #make a list of lower case words in the question

        needs_sql = any(word in question_lower for word in self.sql_keywords)
        needs_rag = any(word in question_lower for word in self.rag_keywords)

        if needs_sql and needs_rag:
            return "HYBRID"
            
        if needs_sql:
            return "SQL"
            
        return "RAG"