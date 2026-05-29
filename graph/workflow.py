from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.research_agent import research_agent
from agents.coding_agent import coding_agent
from agents.analysis_agent import analysis_agent
from agents.rag_agent import rag_agent

from agents.supervisor_agent import supervisor_agent


class AgentState(TypedDict):

    query: str

    research_output: str
    coding_output: str
    analysis_output: str
    rag_output: str


workflow = StateGraph(AgentState)

workflow.add_node("research", research_agent)
workflow.add_node("coding", coding_agent)
workflow.add_node("analysis", analysis_agent)
workflow.add_node("rag", rag_agent)

workflow.set_conditional_entry_point(
    supervisor_agent,
    {
        "research": "research",
        "coding": "coding",
        "analysis": "analysis",
        "rag": "rag"
    }
)

workflow.add_edge("research", END)
workflow.add_edge("coding", END)
workflow.add_edge("analysis", END)
workflow.add_edge("rag", END)

app = workflow.compile()

