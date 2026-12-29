from langgraph.graph import StateGraph
from typing import TypedDict

class SalaryCalculator(TypedDict):
    empl_name: str
    basic_salary: int
    deduction: int
    net_salary: int

def CalculateSalary(state: SalaryCalculator):
    net_salary = basic_salary + deduction
    state['net_salary'] = net_salary
    return state 

graph= StateGraph(SalaryCalculator)
