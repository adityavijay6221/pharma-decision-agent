from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
# lOADING THE ENVIRONMENT VARIABLES
from dotenv import load_dotenv
load_dotenv()
openai_api_key=os.getenv('OPENAI_API_KEY')

# BUILDING THE VECTOR STORE
def build_vector_store():
    # LOADING THE DOCUMENTS
    loader_1=TextLoader('data/doctor_notes.txt')
    loader_2=TextLoader('data/guidelines.txt')
    loader_3=TextLoader('data/market_trends.txt')
    docs=loader_1.load()+loader_2.load()+loader_3.load()
    # CHUNKING THE DOCUMENTS
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    split_docs=text_splitter.split_documents(docs)
    #EMBEDDING THE DOCUMENTS
    embeddings=OpenAIEmbeddings(model='text-embedding-3-small',openai_api_key=os.getenv('OPENAI_API_KEY'))
    vector_store=FAISS.from_documents(split_docs,embeddings)
    vector_store.save_local('embeddings')
    print('Vector store built and saved locally.')
    
    
# SETTING UP RETRIEVAL FUNCTION    
def retrieve_context(query: str):
    embeddings=OpenAIEmbeddings(model='text-embedding-3-small',openai_api_key=os.getenv('OPENAI_API_KEY'))
    vector_db = FAISS.load_local("embeddings", embeddings,allow_dangerous_deserialization=True)

    docs = vector_db.similarity_search(query, k=3) # Query ---- Embedded Query ---- Similarity Search in Vector DB ---- Top 3 Relevant Chunks Retrieved

    context = "\n".join([d.page_content for d in docs])
    return context    
    
if __name__ == "__main__":
    build_vector_store()
    query = "What are the latest market trends in pharmaceuticals?"
    context = retrieve_context(query)
    print("Retrieved Context:\n", context)
    