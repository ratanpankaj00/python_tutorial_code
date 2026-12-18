secret_number = 45.0

no_of_guesses = 0
while no_of_guesses <=5 : 
    user_guess = float(input("Please enter a number: "))
    if user_guess == secret_number:
        print("Hurray! You get it")
        break
    else :
        print("Try again")
    no_of_guesses = no_of_guesses + 1
