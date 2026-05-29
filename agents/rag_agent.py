from rag.retrieve import retriever
from langchain_groq import ChatGroq
from agents.llm import llm

def rag_agent(state):

    query=state["query"]
    docs=retriever.get_relevant_documents(query)
    context= "/n".join(
        [doc.page_content for doc in docs] )
    
    prompt=f"""
     answer the query using context:

     context:{context}
     question:{query}

     """
    
    response=llm.invoke(prompt)
    return {"rag_output":response.content}