# hybrid_executor.py

from src.retriever import Retriever
from src.text_to_sql import TextToSQLTranslator
from src.query_router import QueryRouter

class HybridExecutor:
    """
    Simple Hybrid Executor:
    - Routes the query
    - Calls RAG retriever if needed
    - Calls Text-to-SQL if needed
    - Returns both results together
    """

    def __init__(self, router=None, retriever=None, text_to_sql=None):
        # Use existing machines or default ones if not provided
        self.router = router if router else QueryRouter()
        self.retriever = retriever if retriever else Retriever(top_k=5)
        self.text_to_sql = text_to_sql if text_to_sql else TextToSQLTranslator()

    def execute(self, query, filters=None):
        """
        query: natural language question
        filters: optional metadata filters for RAG (store, month, etc.)
        """

        # Step 1: Route the query
        route_type = self.router.route_query(query)

        output = {
            "route_type": route_type,
            "rag_result": None,
            "sql_result": None
        }

        # Step 2: RAG retrieval
        if route_type in ["RAG", "HYBRID"]:
            output["rag_result"] = self.retriever.retrieve(query=query, filters=filters)

        # Step 3: Text-to-SQL
        if route_type in ["SQL", "HYBRID"]:
            sql = self.text_to_sql.generate_sql(query)
            # For POC, we just return the SQL generated (execution can be simulated)
            output["sql_result"] = {
                "sql": sql,
                "result": "Simulate execution on dataframe or database"
            }

        return output
