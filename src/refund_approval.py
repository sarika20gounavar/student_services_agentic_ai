from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


class Refund(TypedDict):
    student: str
    amount: int
    approved: bool
    result: str


# Node 1: Prepare the refund request
def prepare_refund(state: Refund):
    print(f"Preparing refund of ₹{state['amount']} for {state['student']}...")
    return {"result": "Waiting for human approval"}


# Node 2: Pause execution and ask a human for approval
def approval_gate(state: Refund):
    decision = interrupt({
        "message": "Approve this refund?",
        "student": state["student"],
        "amount": state["amount"],
    })
    return {"approved": decision}


# Node 3: Call simulated refund API only when approved
def process_refund(state: Refund):
    if state["approved"] is True:
        # Mock API — no real money transfer
        print("MOCK REFUND API CALLED")
        return {"result": "Refund approved and simulated"}
    return {"result": "Refund rejected"}


# Build and compile the graph with a checkpointer (required for interrupts)
builder = StateGraph(Refund)
builder.add_node("prepare", prepare_refund)
builder.add_node("approval", approval_gate)
builder.add_node("process", process_refund)
builder.add_edge(START, "prepare")
builder.add_edge("prepare", "approval")
builder.add_edge("approval", "process")
builder.add_edge("process", END)

graph = builder.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    config = {"configurable": {"thread_id": "student-001"}}
    request: Refund = {
        "student": "Rahul",
        "amount": 2000,
        "approved": False,
        "result": "",
    }

    # Start workflow (pauses at approval_gate)
    result = graph.invoke(request, config=config)
    print("Paused:", result["__interrupt__"])

    # Collect human decision — only exact "approve" returns True
    decision = input("Enter approve or reject: ").strip().lower()
    final_result = graph.invoke(
        Command(resume=(decision == "approve")),
        config=config,
    )
    print("Final result:", final_result)