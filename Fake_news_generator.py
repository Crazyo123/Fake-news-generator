import random

Subjects = ["Shahrukh Khan", "Virat Kohli",
            "Prime Minister", "Nirmala Sitaraman", "Auto Driver"]

actions = ["launches", "cancels", "dance with", "eats", "declares war"]

places_or_things = ["at Red Fort", "in mumbai local train",
                    "a plate of samosa", "inside Parliament", "at Ganga ghat"]

while True:
    subject = random.choice(Subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {places_or_thing}"
    print("\n"+headline)

    user_input = input(
        "Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

print("\nGood Bye")
