from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class StudentPerformance(TypedDict):
    english: float
    maths: float
    science: float
    total_marks: float
    obtained_marks: float 
    percentage: float
    average: float

def total_marks(state: StudentPerformance):
    total=state['english']+state['maths']+state['science']
    return {"total_marks": total}

def percentage(state: StudentPerformance):
    total= state["english"]+state["maths"]+state["science"]
    percentage=(total / 300)*100
    return {"percentage": percentage}

def average(state:StudentPerformance):
    average=state["english"]+state["maths"]+state["science"]
    return {"average": average/3}

workflow= StateGraph(StudentPerformance)

workflow.add_node("total_marks", total_marks)
workflow.add_node("percentage", percentage)
workflow.add_node("average", average)

workflow.add_edge(START, "total_marks")
workflow.add_edge(START, "percentage")
workflow.add_edge(START, "average")
workflow.add_edge("total_marks", END)
workflow.add_edge("percentage", END)
workflow.add_edge("average", END)

app = workflow.compile()

result = app.invoke({
    "english": 85,
    "maths": 75,
    "science": 90
})


print("Total Marks:", result["total_marks"])
print("Percentage:", result["percentage"])
print("Average:", result["average"])