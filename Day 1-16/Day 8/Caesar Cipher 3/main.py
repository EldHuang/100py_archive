# TODO-1: Import and print the logo from art.py when the program starts.
import art

print(art.logo)


alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# TODO-2: What happens if the user enters a number/symbol/space?


def caesar():
    go_again = "y"
    while go_again == "y":

        encode_or_decode = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
        original_text = input("Type your message:\n").lower()
        shift_amount = int(input("Type the shift number:\n"))

        output_text = ""

        for character in original_text:
            if encode_or_decode == "decode":
                shift_amount *= -1

            if character in alphabet:
                shifted_position = alphabet.index(character) + shift_amount
                shifted_position %= len(alphabet)
                output_text += alphabet[shifted_position]
            else:
                output_text += character
        print(f"Here is the {encode_or_decode}d result: {output_text}")

        go_again = input("Go Again? 'y' for yes, 'n' for no >>> ").lower()


    print("Goodbye!")

# TODO-3: Can you figure out a way to restart the cipher program?


caesar()

