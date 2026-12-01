PLACEHOLDER = "[name]"

with open("./Input/Names/invited_names.txt", "r") as file:
    names = file.read().splitlines()
    #print(names)

with open("./Input/Letters/starting_letter.txt", "r") as file:
    content = file.read()
    #print(content)

for name in names:
    with open(f"./Output/ReadyToSend/letter_for_{name}.txt", "w") as output_letter:
        output_letter.write(content.replace(PLACEHOLDER, name))
