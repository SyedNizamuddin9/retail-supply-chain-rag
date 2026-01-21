

from sentence_transformers import SentenceTransformer


class EmbeddingEngine:
    def __init__(self):#add a sentence transformer model as attribute for this class
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_texts(self,texts):
        """convert list of texts into embeddings"""
        embeddings = self.model.encode(texts)
        return embeddings
