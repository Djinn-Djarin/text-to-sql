from typing import TypedDict, Annotated, Optional
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    # add_messages ensures new messages are appended, not overwritten
    messages: Annotated[list, add_messages]
    plan: Optional[str]
