print("Welcome to the Saturday Night Quiz")

name = input("What is your name? ")
print(f"Well {name}, Let's get started!")

answer_1 = input("What goes up but never comes down? ")

if answer_1.lower().strip() in ["age", "your age"]:
    print("Correct!")

else:
    print("Not quite. The answer is your age.")

answer_2 = input("What do you call a fly with no wings? ")

if answer_2.lower().strip() in ["walk", "a walk"]:
    print("Correct!")

else:
    print("Not quite. The answer is a walk.")

answer_3 = input("What has keys but can't unlock any doors? ")

if answer_3.lower().strip() in ["piano", "a piano"]:
    print("Correct!")

else:
    print("Not quite. The answer is a piano.")

answer_4 = input("What gets wetter the more it dries? ")

if answer_4.lower().strip() in ["towel", "a towel"]:
    print("Correct!")

else:
    print("Not quite. The answer is a towel.")

answer_5 = input("Where do cows like to go on a Saturday night? ")

if answer_5.lower().strip() in ["movies", "to the movies", "to see a movie", "to the moovies", "moovies", "moo-vies"]:
    print("Correct!")

else:
    print("Not quite. The answer is to the moo-vies.")

print("Hope you had fun! See you next time!")