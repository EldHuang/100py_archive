alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

def encrypt(original_text, shift_amount):
    text_list = []
    encrypted_message = ""
    for textList in range(len(text)):
        text_list.append(text[textList])

    for encrypting in range(len(text)):
        next_letter = alphabet.index(text_list[encrypting]) + shift_amount
        if next_letter < 26:
            encrypted_message += alphabet[next_letter]
        elif next_letter >= 26:
            encrypted_message += alphabet[next_letter - 26]

        print(next_letter)
        print(encrypted_message)



encrypt(text, shift)


# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

