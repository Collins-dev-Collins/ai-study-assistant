# all libraries that we will use in our app
import ai_tools
from google import genai
import os
from dotenv import load_dotenv
#Find our hidden api_key in the .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# allows us to communicate with ai api using our api key
client = genai.Client(api_key=api_key)

#Continously runs the loop until a certain option selected
while True:
    ai_tools.show_menu()
    choice = input("\nChoose Option: ")
   
    if choice == "5":
        break
    elif choice == "1":
        #ask the AI model with command specified by user
        try:
            system_prompt = "You are a helpful study assistant."
            user_command = input("ASK AI: ")
            response = client.models.generate_content(
                model = "gemini-2.5-flash",
                contents =f"{system_prompt}\nUser: {user_command}"
            )
            print("AI: ",response.text)
        except Exception as e:
            print("Error: ",e)
    elif choice == "2":
        #Ask user to type notes and saves in a file
        study_notes = input("Enter study notes: ")
        with open("note.txt","a") as file:
            file.write(study_notes+"\n")
        print("Notes saved.")

    elif choice == "3":
        # allows us to read the notes we saved if available
        print("\n ---STUDY NOTES---")
        try:
            with open("note.txt","r") as file:
                for line in file:
                    print("-", line.strip())
        except FileNotFoundError:
            print("Notes not Found.")
    elif choice == "4":
        #shows random motivation
        print("\n Motivation.")
        print(ai_tools.motivate())
    else:
        #if wrong choice is typed it prints a message
        print("Choice selected not found.")