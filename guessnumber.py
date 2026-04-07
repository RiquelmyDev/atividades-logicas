print("TODAY IS THE DAY, YOU SEE THE MOST SHINE MAGICAL SHOW IN HISTORY!")
name = input("But for start... What your name my friend? 🪄   ")
print()

print(f"Okay {name}, let's go start the party! ✨")
input("Press enter for start...")

questions = [
    ["Your number makes a duo?","2"]
]


while True:
    right = False
    for question in questions:
        response = input(f"{question[0]} ? response with (Yes / No) ")
        if response.lower() == ("yes"):
            print(f"So you think in number {question[1]} 🎩🪄")
            right = True
            break
    if not right:
        print()
        print(f"oooh {name}, i couldn't beat you :/ ")

        new_number = input(f"which number were you thinking of? ")
        new_tip = input(f"which tip can you give me to describe that number you were thinking of? ")
        questions.append([new_tip, new_number])


    print()
    response = input(f"{name}, do you want play again? (Yes / No) ")
    if response.lower() != "yes":
        print()
        print(f"Thats great {name}, i see you again another day ;) ")
        break
