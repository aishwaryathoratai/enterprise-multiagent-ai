def supervisor_agent(state):
    query=state["query"].lower()

    if "code"in query:
        return "coding"
    
    elif "research" in query:
        return "research"
    
    elif "document" in query:
        return "rag" 
    
    else:
        return "analysis"