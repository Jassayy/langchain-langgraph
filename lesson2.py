from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage

load_dotenv()
model = init_chat_model("google_genai:gemini-3.5-flash-lite")

messages = [SystemMessage("You are a tutor for a Java developer. Be brief.")]

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break

    # TODO 1: add the user's message to the list
    messages.append(HumanMessage(user_input))
    # TODO 2: call the model with the whole list
    response = model.invoke(messages)
    # TODO 3: add the model's reply to the list
    messages.append(response)
    # TODO 4: print the reply text and the input token count
    input_tokens = response.usage_metadata['input_tokens'] if response.usage_metadata else None
    print(response.text)
    print(f"\n Input tokens : {input_tokens}")