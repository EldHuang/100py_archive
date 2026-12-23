print(r'''
 _                                       
|_t+.__________________......_  /;_      
;________________/     :    \ t""o.\__   
:---|------------------t-----^-`--'  /   
 \__L___________________\____________\   
              ""-. o .--. \--'/  l  .-t+.
                  \ (   l) ;""   : /     
                    l `--" o;      Y      
                    """""";:  .-. :\     
                          ::  '-'  ;\    
                          ;;      : ;   
                           :: bug   ;|   
                           ;'-------';   
                           '"------""    
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

left_right = input("You come to a crossing. Do you want to go left, or right? (L/R)  >>> ")

if left_right == "L" or left_right == "l":
    city = input("You walk for a while before stopping in a city. Then, you hear the alarm go off! There's a fire! Do you jump into the fire to help, or run away? (J/R) >>> ")
    if city == "j" or "J":
        print("You rescued 10 people!")
        hero = input("You are invited to give a speech. Do you accept? (Y/N) >>> ")
        if hero == "Y" or "y":
            print("Dang. You got shot cause someone was jealous of you. Game over :(")
        elif hero == "N" or "n":
            print("The governor thanked you because he didn't want to attend. You got paid 900 million dollars!!! ")
    elif city == "r" or "R":
        print("You got hit in the head with a piece of debris. You died")
    else:
        print("You messed up :(")

elif left_right == "R" or left_right == "r":
    print("You died :(")
else:
    print("Wrong characters. Please try again")