print("How are you?")
response = input()

if response == "good":
    print("That's great to hear!")
elif response == "bad":
    print("I'm sorry to hear that.")
else:
    print("I hope your day gets better!")
    
print("What's your favorite color?")
color = input()
print(f"{color} is a beautiful color!")

import random
colors = ["red", "blue", "green", "yellow", "purple"]

if color in colors:
    print("That's one of my favorite colors too!")
else:
    print("My favorite colors are: " + ", ".join(colors))