from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class EmpDetails(TypedDict):
   name: str 
   salary: float
   hra: float
   da: float
   pf: float
   gross_salary: float
   net_salary: float

def Details(state:EmpDetails):
    name= input("Enter Employee Name: ")
    salary= float(input("Enter Employee Salary: "))
    return {"name": name, "salary": salary}

def calculate_hra_da(state:EmpDetails):
    salary= state['salary']
    hra= salary * 0.20
    da= salary * 0.10
    return{'hra':hra, 'da':da}

def calculate_pf_gross(state: EmpDetails):
    pf= state['salary']
    gross= (state['salary']+state['hra']+state['da'])
    return {"pf":pf, 'gross_salary':gross}

def net_salary(state:EmpDetails):
    net = state['gross_salary'] - state['pf']

    print("\n --EMployee Salary Slip-- ")

    print("Employee Name: ", state["name"])
    print("Salary: ", state["salary"])
    print("HRA: ", state["hra"])
    print("DA: ", state["da"])
    print("PF: ", state["pf"])
    print("Gross Salary: ", state["gross_salary"])
    print("Net Salary: ", state["net_salary"])

    print("--------------------------------------")

graph= StateGraph(EmpDetails)

graph.add_node("Details", Details)
graph.add_node("calculate_hra_da", calculate_hra_da)
graph.add_node("calculate_pf_gross", calculate_pf_gross)
graph.add_node("net_salary", net_salary)

graph.add_edge(START, "Details")
graph.add_edge("Details", "calculate_hra_da")
graph.add_edge("calculate_hra_da", "calculate_pf_gross")
graph.add_edge("calculate_pf_gross", "net_salary")
graph.add_edge("net_salary", END)

workflow= graph.compile()

result = workflow.invoke({
   "name": "",
   "basic_salary": 0.0,
   "hra": 0.0,
   "da": 0.0,
   "pf":0.0,
   "gross_salary":0.0,
   "net_salary":0.0
})