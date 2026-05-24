from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
class MeetingState(TypedDict):
    notes: str           # input from user
    summary: str         # summarize node
    action_items: list   # action items node
    messages: Annotated[list, add_messages]  # LLM conversation history