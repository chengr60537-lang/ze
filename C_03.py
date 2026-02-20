
def int_cheak():
    while True


    error = "please enter an integer more than / equal to 13."

    try:
        response = int (input("What is the game goal?"))

        if game_goal < 13:
            print(error)
        else:
            return game_goal

    except ValueError:
        print(error)

        # main routine starts here
        game_goal = int_cheng()
        print(game_goal)