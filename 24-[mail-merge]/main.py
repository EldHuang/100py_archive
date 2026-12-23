#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("./Input/Names/invited_names.txt", mode="r") as names:
    for name in names:
        stripped_name = name.rstrip()
        with open("./Input/Letters/starting_letter.txt", mode="r") as letter:
            content = letter.read()
            content = content.replace("[name],", stripped_name+",")
            with open(f"./Output/ReadyToSend/Letter_To_{stripped_name}", mode="w") as written_letter:
                written_letter.write(content)