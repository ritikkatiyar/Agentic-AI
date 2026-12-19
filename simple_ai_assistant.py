import os
from google import genai


#create a gemini client 
client=genai.Client()

#start a chat session
chat=client.chats.create(model="gemini-3.8-flash")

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