

from src.embedding import EmbeddingEngine
from src.vector_store import get_collection

class Retriever:
    def __init__(self,top_k = 5):
        self.embedder = EmbeddingEngine()
        self.collection = get_collection()
        self.top_k = top_k
    

    def retrieve(self,query:str,filters:dict):#query to embed to topk similarities based in store ot month filters 
        """query: Natural language question
           filters : meta data like month store
        """

        #convert question to embedding
        query_embedding = self.embedder.embed_texts(query)

        #vector search
        results  = self.collection.query(
             query_embeddings= [query_embedding],
             n_results= self.top_k,
             where = filters
             )
        
        return results


