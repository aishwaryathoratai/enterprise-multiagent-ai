from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

data_path="data/"
def create_vectorestore():
    documents=[]
    for file in os.listdir(data_path):
        if file.endswith(".pdf"):
            document=PyPDFLoader(os.path.join(data_path,file))
            docs= document.load()
            documents.extend(docs)

    #splitter
    text_splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks=text_splitter.split_documents(documents)

    #embedding
    embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    #vectoreStore

    vectore_store=FAISS.from_documents(chunks,embeddings)
    vectore_store.save_local("rag/vectorestore/faiss_index")

print("vectore DB Created")
if __name__=="__main__":
    create_vectorestore()

print("sucessfull")