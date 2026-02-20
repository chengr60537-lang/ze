# functions go here


def int_cheng():
    """checks user response to a question is yes / no (y/n), returns yes or no """
    error ="Please enter an integer more than / equal to 13."
    while True:
        try:
            response = int(input('What is the game goal?'))

            if response < 13:
                print(error)
            else:
                return response


        except ValueError:
            print(error)


    # testing loop
    while True:
        want_instructions = yes_no("Do you want to see the instructions?")
    print("we chose {want_instructions}")

    print("we done")