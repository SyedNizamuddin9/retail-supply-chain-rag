

from src.data_loader import load_store_summary
from src.row_to_text import row_to_text
from src.embedding import EmbeddingEngine
from src.vector_store import add_to_vector_store
from src.retriever import Retriever
from src.llm_ans_gen import LLMAnswerGenerator


def main():
    print("Retail Supply Chain RAG project Started")
    df = load_store_summary() #load the raw csv data

    # #convert raw tabular data to text
    # texts = [row_to_text(row) for _,row in df.iterrows()]

    #text, ids, metadata
    texts = []
    metadatas = []
    ids = []

    for idx, row in df.iterrows():
        text = row_to_text(row)
        texts.append(text)



        metadatas.append({
            "store" : row["store"],
            "article": row["article"],
            "month" : row["month"]
            })
        

        ids.append(f"row_{idx}")


    #convert list of texts in to embeddings
    embedder = EmbeddingEngine()
    embeddings = embedder.embed_texts(texts)


    #store inthe Vector DB
    add_to_vector_store(
        texts = texts,
        embeddings = embeddings,
        metadatas = metadatas,
        ids = ids)
    
    print('Vector Store Populated Successfully')


    print("Test Retreival started")
    retriever = Retriever(top_k = 30)
    #parameters passed into 
    query = "Which articles had stock issues in Store S1 in May and what is stock out quantity"
    filters = {"store": "Store1"}
    results = retriever.retrieve(query, filters)

    print("\nRetrieved Documents:")
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        print("-", doc)
        print("  metadata:", meta)

    #-----LLManswerGenerator----#
    #instantiate a llmclass object with llama3 as mode atta
    answer_generator = LLMAnswerGenerator(model_name="llama3")
    #get the retrived text
    retrieved_texts = results["documents"][0]
    #using the generate answer , use query, retrived text as context based on prompt generate answer
    answer = answer_generator.generate_answer(query, retrieved_texts)

    print("\nGenerated Answer:")
    print(answer)


    #quickchecks
    print("Total rows:", len(texts))
    print("Embedding shape:", embeddings.shape)


    



if __name__  == "__main__":
    main()  