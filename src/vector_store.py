

#step1 client , make a connection to the DB engine
import chromadb # DB engine
# from chromadb.config import Settings #control persistence


import chromadb

def get_chroma_client(): #entry into the DB engine
    return chromadb.PersistentClient(
        path="chroma_db"
    )




#step2.1 reset collection
def reset_collection(name="store_embeddings"):
    client = get_chroma_client()
    try:
        client.delete_collection(name)
        print("Vector store reset successfully")
    except:
        print("No existing vector store found")

#step2 create a collection
def get_collection(name = "store_embeddings"):
    client = get_chroma_client()#get the client for conneciton to DB engine
    return client.get_or_create_collection(name = name)#make the collection, with anme inside the DB

#step3 add recod into teh collection
def add_to_vector_store(texts, embeddings, metadatas,ids):
    client = get_chroma_client()
    #get the table where you want to store
    collection = get_collection()

    collection.add(
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
        ids = ids
        )
    


