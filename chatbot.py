import random

def chatbot():

    jokes = [
        "College life itni confusing hai ki assignment aur love life dono deadline ke baad yaad aate hai 😂",
        
        "Programmer ki life bhi ajeeb hoti hai... Bug hatao to 3 naye bugs paida ho jaate hai 😭",
        
        "BCA student ka asli talent? 5 minute padhke bolna — 'haan haan sab samajh aa gaya' 😎",
        
        "Dil tootne se zyada dard tab hota hai jab code run na ho aur error bhi samajh na aaye 💀",
        
        "Teacher: Practical kisne kiya?\nMe: Sir logically to sab samajh aa gaya 😅"
    ]


    shayari = [
        "Code bhi kya cheez hai janaab,\nEk error aaye to raat bhar neend nahi aati 💻✨",

        "Sapne woh nahi jo sote waqt aate hai,\nSapne woh hai jo placement laake dikhate hai 🚀",

        "Mehnat itni khamoshi se karo,\nKi success LinkedIn post ban kar bole 🔥",

        "College ki yaadein bhi ajeeb hoti hai,\nAttendance kam aur memories zyada hoti hai ❤️",

        "Har baar girkar uthna seekh raha hu,\nZindagi ko thoda-thoda jeetna seekh raha hu 💫"
    ]


    thoughts = [
        "Success ka shortcut nahi hota, consistency hi asli magic hai ✨",

        "Aaj struggle hai to kal story bhi powerful hogi 💪",

        "Khud par trust rakho, ek din sab possible lagega 🚀",

        "Skills future banati hai, sirf marks nahi 🔥",

        "Small progress is still progress 😊"
    ]


    print("🤖 Smart Chatbot Started!")
    print("Type 'bye' to exit.\n")


    while True:

        user_input = input("You: ").lower()

        
        if "joke" in user_input or "funny" in user_input:
            print(" random.choice(jokes), \n")

        
        elif "shayari" in user_input or "poetry" in user_input:
            print(", random.choice(shayari),\n")

        
        elif "thought" in user_input or "motivate" in user_input or "mood" in user_input:
            print(" random.choice(thoughts), \n")

       
        elif "hello" in user_input or "hi" in user_input:
            print("Hello Jaydeep ji! Kaise ho?\n")

        elif "batao" in user_input or "tum" in user_input:
            print("Bas Sir ,ap thik to me bhi..\n")
            print("Or Sir kaise raha aj ka din ?")
        
        elif "bye" in user_input:
            print("Goodbye! Keep growing and coding")
            break

        else:
            print("Sorry, mujhe samajh nahi aaya \n")


chatbot()