from agents.llm import llm
def coding_agent(state):
    query=state["query"]
    prompt=f""" 
 you are an expert python devloper.
 solve this task.

 {query}
 """
    response=llm.invoke(prompt)
    return {"coding_output":response.content}