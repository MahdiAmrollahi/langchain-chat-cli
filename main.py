from langchain.prompts import (
    HumanMessagePromptTemplate,
    ChatPromptTemplate,
    MessagesPlaceholder,
)
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.chat_history  import InMemoryChatMessageHistory
import os

load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

memory = InMemoryChatMessageHistory()

prompt = ChatPromptTemplate(
    input_variables=["content"],
    messages=[
        MessagesPlaceholder(variable_name="messages"),
        HumanMessagePromptTemplate.from_template("{content}"),
    ],
)


chain = prompt | llm

while True:
    content = input(">> ")
    if content.lower() in ["exit", "quit"]:
        break
    result = chain.invoke({"content": content, "messages": memory.messages})
    print(result.content)
    memory.add_user_message(content)
    memory.add_ai_message(result.content)
