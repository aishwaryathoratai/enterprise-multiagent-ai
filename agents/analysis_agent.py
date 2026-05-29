from agents.llm import llm
def analysis_agent(state):
    query=state["query"]
    prompt=f""" 
 analyze this problem deeply.
 {query}

 """
    response=llm.invoke(prompt)
    return {"analysis_output":response.content}