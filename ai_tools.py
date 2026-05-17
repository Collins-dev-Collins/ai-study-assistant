
#This function displays available features on our productivity tool
def show_menu():
    print("\n === AI STUDY ASSISTANT ===")
    print("1. Ask AI.")
    print("2. Save Study notes.")
    print("3. View notes.")
    print("4. MOTIVATION.")
    print("5. EXIT.")

#this function will use random library to choose
# motivation randomly

def motivate():
    quotes = [
        "Consistency beats talent.",
        "Small daily progress compounds.",
        "Projects build careers.",
        "AI rewards builders."
    ]
    import random 
    
    return random.choices(quotes)