
from google import genai
import os

# step 1: connect to google-genai
client = genai.Client(
    api_key=os.environ["GEMINI_AI_KEY"]
)

# step 2: make a chat history
chats = client.chats.create(
    model="gemini-3.5-flash-lite"
) 

print("Ask me anything!")
print("type 'exit' to end conversation")

# step 3: ask question
while True:
    question = input("\nYou: ")

    # step 4: end conversation
    if question.lower()=="exit":
        print("thankyou, nice to see you")
        break

    # step 5: if no question
    if not question:
        print("Please enter a valid question")
        continue

    # step 6: boat response
    try:
        response = chats.send_message(question)
        print("\nGemini: ", response.text)

    except Exception as e:
        print("something went wrong", e)
        