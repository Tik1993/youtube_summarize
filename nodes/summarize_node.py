from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from workflow.state import OutputState, OverallState

llm = ChatOpenAI(model="gpt-4o", temperature=0) 

summarize_instructions = """
You are a summary assistant. 
Your task is to create a clear, human-readable summary. 

You are given a summary within ###:
###
{summary}
###
"""
def summarize_node(state:OverallState)->OutputState:
    system_message = summarize_instructions.format(summary=state["transcript"])
    summary=llm.invoke([SystemMessage(content=system_message)])
    state["summary"]=summary.content 

    return state