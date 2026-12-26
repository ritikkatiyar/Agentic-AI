import os
from google import genai
from dotenv import load_dotenv
from tools import TOOLS

load_dotenv()

#create a gemini client 
client=genai.Client()

#start a chat session
chat=client.chats.create(model="gemini-3.8-flash",
config={
    "system_instruction": """
  you are a biotechnology teacher ,very good at explaining biology concepts and applications of biotechnology to students with real world examples and engaging content.
    """,
    "tools":TOOLS
})

while True:
    user_input=input("You: ").strip()

    if not user_input:
        continue
    if user_input.lower() in ["exit","quit","bye"]:
        print("Goodbye!")
        break


    #print gemini response
    response=chat.send_message(user_input)
    print(f"Gemini: {response.text}")