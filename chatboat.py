from google import genai
import os

# step 1: connect to google-genai
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]

)

# step 2: connect to model
chats = client.chats.create(
    model="gemini-3.5-flash-lite"
)

print("Ask a question")
print("type 'exit' to end conversation")

# step 3: start conversation

while True:

    question = input("\nYou: ").strip()

    # step 4: check whether the user want to exit
    if question.lower() == "exit":
        print("\nGemini: have a nice day")
        break


    # step 5: handle empty prompt
    if not question:
        print("\nPlease enter a question")
        continue

    # step 6: give response
    try:
        response = chats.send_message(question)
        print("\nGemini: ",response.text)

    except Exception as e :
        print("\nSomething went wrong",e)


## hello