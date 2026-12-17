#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

FOLDER_PATH = "Intermediate/Day 24 - Snake Game With High Score and Mail Merge/Mail Merge"

with open(FOLDER_PATH + "/Input/Letters/starting_letter.txt") as letter:
    starting_letter = letter.read()

with open(FOLDER_PATH + "/Input/Names/invited_names.txt") as invited_names:
    names = invited_names.readlines()
    


for name in names:
    name = name.strip()
    with open(FOLDER_PATH + f"/Output/ReadyToSend/{name}_invite.txt", mode="w") as invite:
        invite.write(starting_letter.replace("[name]", name))
        



