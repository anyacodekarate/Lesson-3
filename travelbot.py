import re, random

destination={"beaches":["Juhu beach","Goa","Bali"],"mountains":["himalyas","alps","mount everest"],"cities":["New york","Pune","Mumbai","Tokyo"]}

jokes=["A scarecrow got a medal because he was outstanding in his field.","I heard a rumor about butter, but I'm not spreading it.","A bear with no teeth is a gummy bear."]

def clean(text):
    return re.sub(r"\s+"," ",text.strip().lower())

def menu():
    print("\n\n\nI can")
    print("recommend you on places.Type recommend to suggest places") 
    print("offer packing tips.Type pack to get the tips")
    print("Some funny jokes..type joke to get a funny joke")
    print("Type bye or exit to end the conversation")    

def joke():
    print("Travelbot:",random.choice(jokes))
def packingtips():
    place=clean(input("Where do you want to go?"))
    days=int(input("How many days you want to go?"))
    print("The tips for packing is :\n take proper clothes\n carry battery or charger with you\ntake wether you have your important things or not")
def recommend():
    preference=clean(input("beaches , mountains or cities "))
    if preference in destination:
        suggest=random.choice(destination[preference])

print("Hello! I'm TravelBot") 
name=input("your name") 
print(f"nice to meet you {name}!")

menu()
while True:
    userinput=normalize_input(input(f"{name}"))
    if"recommend"in userinput or "suggest"in userinput:
        recommend()
    elif"pack"in userinput or "packing"in userinput:
        packingtips()
    elif"joke"in userinput or "funny"in userinput:
        joke()
    elif"help"in userinput:
        menu()
    elif"exit"in userinput or "bye"in userinput:
        print("Travelbot:Safe travels ! goodbye")
        break
    else:
        print("travelbot:Could you please rephrase?")

if name=="_main_":
    chat()

