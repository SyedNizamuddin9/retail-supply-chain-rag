

from src.data_loader import load_store_summary
from src.row_to_text import row_to_text
from src.embedding import EmbeddingEngine
from src.vector_store import add_to_vector_store
from src.vector_store import reset_collection
from src.retriever import Retriever
from src.llm_ans_gen import LLMAnswerGenerator
from src.structured_data_source import StructuredDataSource
from src.text_to_sql import TextToSQLTranslator

from src.hybrid_executor import HybridExecutor
from src.final_llm_ans_gen import HybridLLMAnswerGenerator


def main():
    print("Retail Supply Chain RAG project Started")
    #Reset vector store for fresh embeddings
    reset_collection()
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
            "month" : row["month"],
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

    #Iniitialize Hybrid Executor
    executor = HybridExecutor()#query router class object is inside this 
    final_answer_generator = HybridLLMAnswerGenerator()

    # Example query
    query = "Which articles in Store1 had the highest stock-out events in May and why?"
    filters = {"store": "Store1"}

    output = executor.execute(query, filters)
    final_answer = final_answer_generator.generate_answer(question=query,output=output)


    #checking the output
    print("\nRoute Type:", output["route_type"])
    print("\nRAG Result:")
    for doc in output["rag_result"]["documents"][0]:
        print("-", doc)

    print("\nSQL Result:", output["sql_result"])

    #checkign the final hybrod anser 
    print("\nFinal Answer:\n", final_answer)

    



if __name__  == "__main__":
    main()