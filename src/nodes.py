from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from src.state import MeetingState
from langchain_core.messages import HumanMessage, SystemMessage

llm = ChatOllama(model="phi3:mini")

# Prompts
summarize_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional AI assistant that helps summarize meeting notes clearly and concisely."),
    ("human", "Summarize the following notes: {notes}")
])
action_items_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional AI assistant that extracts action items from meeting notes."),
    ("human", "Extract all action items from the following notes: {notes}")
])


# Nodes
# Agent Node - just checks state
def agent_node(state: MeetingState):
    messages = state["messages"]
    if not messages: # add initial message when messages is empty
        messages = [
            SystemMessage(content="You are a helpful AI meeting assistant."),
            HumanMessage(content=f"Process these meeting notes: {state['notes']}")
        ]
    response = llm.invoke(messages)
    return {"messages": [response]}

def action_items_node(state: MeetingState):
    # 1. get notes from state
    notes = state["notes"]
    # 2. make the prompt
    prompt = action_items_prompt.invoke({"notes": notes})
    # 3. call LLM
    response = llm.invoke(prompt)
     # 4. return to state (match the state field name!)
    return {"action_items": response.content}



def summarize_node(state: MeetingState):
    # 1. get notes from state
    notes = state["notes"]
    # 2. make the prompt
    prompt = summarize_prompt.invoke({"notes": notes})
    # 3. call LLM
    response = llm.invoke(prompt)
    # 4. return to state
    return {"summary": response.content}

# Conditional Edge Logic
def should_continue(state: MeetingState):
    if not state["summary"]:
        return "summarize_node"
    elif not state["action_items"]:
        return "action_items_node"
    else:
        return "END"  # return as string