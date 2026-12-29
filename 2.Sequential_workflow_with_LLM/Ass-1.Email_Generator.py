from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()

llmmodel=ChatGroq(model="openai/gpt-oss-120b")

class Email(TypedDict):
    email:str
    purpose:str
    subject: str
    body: str

def subject(state:Email):
    prompt= f"Generate a one line subject for {state["purpose"]}"
    response= llmmodel.invoke(prompt)
    return {"subject": response.content}

def body(state:Email):
    prompt= f"Generate a 10 line professional email for {state["subject"]}"
    response= llmmodel.invoke(prompt)
    return {"body": response.content}
    
def final_mail(state:Email):
    print("Purpose of the email: ", state["purpose"])
    print("Subject: ", state["subject"])
    print("Body: ", state["body"])
    return {}

workflow= StateGraph(Email)

workflow.add_node("subject", subject)
workflow.add_node("body", body)
workflow.add_node("final_mail", final_mail)
    
workflow.add_edge(START, "subject")
workflow.add_edge("subject", "body")
workflow.add_edge("body", "final_mail")
workflow.add_edge("final_mail", END)
    
app = workflow.compile()

user_input = {"purpose":"For taking leave tommorow"}
result = app.invoke(user_input)
print("\n--- Generated Email ---")
print("Subject:", result["subject"])
print("Body:", result["body"])