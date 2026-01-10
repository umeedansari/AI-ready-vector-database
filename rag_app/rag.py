# rag_app.py
import os
from typing import List
from ..config.config import * 
from langchain_community.vectorstores import FAISS
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain_core.documents import Document



def load_faiss_store() -> FAISS:
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        api_key=gemini_config.api_key,
    )

    vector_store = FAISS.load_local(
        storage_config.gold_faiss_path,
        embeddings,
        allow_dangerous_deserialization=True,
    )
    return vector_store



def get_retriever():
    vector_store = load_faiss_store()
    return vector_store.as_retriever(
        search_type="similarity",  
        search_kwargs={"k": 5},
    )



def get_gemini_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        api_key=gemini_config.api_key,
        temperature=0.2,
    )



def get_rag_chain():
    retriever = get_retriever()
    llm = get_gemini_llm()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
    )
    return qa_chain



def ask(question: str):
    rag_chain = get_rag_chain()
    result = rag_chain.invoke({"query": question})

    answer = result["result"]
    sources: List[Document] = result["source_documents"]

    print("\n================ ANSWER ================\n")
    print(answer)

    print("\n============= SOURCES ==================\n")
    for doc in sources:
        print(
            f"- doc_id={doc.metadata.get('doc_id')} | "
            f"chunk_index={doc.metadata.get('chunk_index')}"
        )




