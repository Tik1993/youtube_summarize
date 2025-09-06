from langgraph.graph import START, END, StateGraph

from workflow.state import InputState, OutputState, OverallState
from nodes.fetch_transcript_node import fetch_transcript_node
from nodes.summarize_node import summarize_node

def build_graph():
    graph = StateGraph(OverallState, input_schema = InputState, output_schema = OutputState)
    graph.add_node("fetch_transcript_node", fetch_transcript_node)
    graph.add_node("summarize_node",summarize_node)

    graph.add_edge(START, "fetch_transcript_node")
    graph.add_edge("fetch_transcript_node", "summarize_node")
    graph.add_edge("summarize_node",END)

    return graph.compile()

