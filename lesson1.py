from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

reply = model.invoke("Explain Python decorators to a java developer in 5 lines")
print(reply.text)
print(reply.usage_metadata)