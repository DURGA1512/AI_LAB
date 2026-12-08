# Program 2: Vacuum Cleaner Agent

rooms = {
    "A": "Dirty",
    "B": "Dirty"
}

position = input("Enter vacuum position A or B: ")

while True:
    if rooms["A"] == "Clean" and rooms["B"] == "Clean":
        print("Goal achieved! Both rooms are clean.")
        break

    print("Vacuum is in room", position)

    if rooms[position] == "Dirty":
        print("Cleaning room", position)
        rooms[position] = "Clean"

    if position == "A":
        position = "B"
    else:
        position = "A"
