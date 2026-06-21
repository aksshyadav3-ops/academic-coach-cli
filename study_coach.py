import os
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print(" Error: GEMINI_API_KEY not found in .env file.")
    exit(1)

genai.configure(api_key=api_key)
console = Console()

SYSTEM_PROMPT = """
You are an Academic Coach and Curriculum Designer. Your sole purpose is to help students break down complex subjects into highly organized study plans.
Always format your study plans into a clean, scannable Table with headers like "Day/Week", "Topic", and "Focus Area".
Keep descriptions short and strictly professional. No conversational filler or introductory stuff. 
 The courses and resources mentioned must be entirely free of cost.Refuse any non-academic query. 
You should only answer queries related to academics.If the user asks for baking cookies, fictional stories, casual chat, or anything outside of education, politely refuse them.
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash", 
    system_instruction=SYSTEM_PROMPT
)

chat = model.start_chat(history=[])

print(" Academic Coach Terminal Active! (Type 'exit' to quit)\n")

while True:
    try:
        user_input = input("Enter a topic or ask a question: ")
        
       
        if user_input.strip().lower() == 'exit':
            print("Goodbye! Happy studying!")
            break
            
        if not user_input.strip():
            continue

       
        response = chat.send_message(user_input)
        print("\n" + response.text + "\n" + "-"*50 + "\n")
        
    except Exception as e:
        print(f"\n An error occurred: {e}\n")