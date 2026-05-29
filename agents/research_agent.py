from agents.llm import llm

def research_agent(state):
    query=state["query"]
    prompt=f"""
    you are research expert.

    research this topic deeply:
    {query}
  """
    response=llm.invoke(prompt)
    return {"research_output":response.content}
