#pichle code tak json horizontally aa rhi thi ab indent keyword argument use kr rhe hai
from openai import OpenAI
from dotenv import load_dotenv 
import json 
import os #File hai ya nai (path.exsist) check krna hai 

CHAT_FILE = "chat_history.json"
def get_open_ai_client():
    load_dotenv()
    return OpenAI()

def chat_with_ai(messages):
    response = client.responses.create(
        model = "gpt-5.1",
        input = messages
    )
    return response.output_text
def load_chat_history():
    if os.path.exists(CHAT_FILE):
        with open (CHAT_FILE,"r") as file_obj:
            return json.load(file_obj),False
        
    else :
        messages = [{"role":"assistance" , 
                     "content":(
                         "You are a helpful python tutor."
                         "You must answer ",
                         "If the user asks anythong else not related to python ." 
                         "Do not answer at all and politely refuse")}]
                    
        return  messages,True

def save_chat_history(messages):
    with open(CHAT_FILE,"w") as file_obj:
        json.dump(messages,file_obj,indent = 4)

try:
    client = get_open_ai_client()
    messages,is_new_chat = load_chat_history()
    if is_new_chat:
        print("Welcome To PYMENTOR-Your AI Python Tutor")
        print("You can ask me anything related to Python")
        print("TYpe exit anytime to save the chat and leave")

    else :
        print("Chat resumed ! Type exit to quit")
    while True:
        user_input = input("You:")
        if user_input.lower() == "exit":
            save_chat_history(messages)
            print("Chat Saved.GoodBye!")
            break
        messages.append({"role":"user","content":user_input})
        ai_response = chat_with_ai(messages)
        print("AI:ai_response")
        messages.append({"role":"assistant","content":ai_response})

except Exception as ex:
    print("Error:",ex)



