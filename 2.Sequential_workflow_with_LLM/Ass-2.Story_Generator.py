from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llmmodel=ChatGroq(model="openai/gpt-oss-120b")

class Story(TypedDict):
    title: str
    topic: str
    characters: str
    complete_story: str

def generate_title(state: Story):
    prompt=(f"Generate a one line title for {state["topic"]} reply with only the title")
    response= llmmodel.invoke(prompt)
    return {"title": response.content}

def generate_characters(state: Story):
    prompt=(f"Story Topic: {state['topic']}"
    f"Story Title: {state['title']}"
    "Create 2 to 4 brief, interesting characters with names and roles")
    response= llmmodel.invoke(prompt)
    return {"characters": response.content}

def generate_story(state: Story):
    prompt=(f"Write a complete short story based on the following: "
    f"Title: {state['title']}"
    f"Topic: {state['topic']}"
    f"Characetrs: {state['characters']}")
    response= llmmodel.invoke(prompt)
    return {"complete_story": response.content}

workflow= StateGraph(Story)

workflow.add_node("generate_title", generate_title)
workflow.add_node("generate_characters", generate_characters)
workflow.add_node("generate_story", generate_story)

workflow.add_edge(START, "generate_title")
workflow.add_edge("generate_title", "generate_characters")
workflow.add_edge("generate_characters", "generate_story")
workflow.add_edge("generate_story", END)

story_graph= workflow.compile()

user_input = {"topic": "Lion and Mouse"}
result = story_graph.invoke(user_input)
print("Title:",result["title"])
print("Characters:", result["characters"])
print("Story:", result["complete_story"])