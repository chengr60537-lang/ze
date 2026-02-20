while True:

    error = "please enter an integer more than / equal to 13."

    try:
        game_goal = int (input("What is the game goal?"))

        if game_goal < 13:
            print(error)
        else:
            print(f"Game goal:{game_goal}")
            break

    except ValueError:
        print(error)