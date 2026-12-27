from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage
from langchain.tools import tool

load_dotenv()


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers"""

    return a * b



model = init_chat_model("google_genai:gemini-3.5-flash-lite")
model_with_tools = model.bind_tools([multiply])

messages = [HumanMessage("What is the captial of france?")]

response = model_with_tools.invoke(messages)


# your question → model asks for a tool → you run it → you send the result back → model answers

messages.append(response)

if response.tool_calls:
    for call in response.tool_calls:
        result = multiply.invoke(call)
        messages.append(result)
    response = model_with_tools.invoke(messages)

print(f"Model: {response.text}")