from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class GradeCalculator(TypedDict):
    name: str
    total_marks: int
    obtained_marks: int
    percentage: float
    grade: str

def CalculatePercentage(state: GradeCalculator):
    t_m: state['total_marks']
    ob_m: state['obtained_marks']

    percentage: (ob_m/t_m)*100
    state['percentage']=percentage

    return state

def Grade(state: CalculatePercentage):
    if state['percentage'] > 90:
        state['grade'] = "A"
    elif state['percentage'] > 75:
        state['grade'] = "B"
    elif state['percentage'] > 55:
        state['grade'] = "C"
    else:
        state['grade'] = "D"
    return state

graph = StateGraph(CalculatePercentage)

# Add nodes to the graph
graph.add_node("CalculatePercentage", CalculatePercentage)
graph.add_node("Grade", Grade)

# Add edges to the graph
graph.add_edge(START, "CalculatePercentage")
graph.add_edge("CalculatePercentage", "Grade")
graph.add_edge("Grade", END)

workflow = graph.compile()

output = workflow.invoke({"total_marks": 500, "obtained_marks":400})
print(output)