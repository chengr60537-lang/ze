import random

# Intialise rounds points
user_points =  0
comp_points =  0
double_user = "no"
# Roll the dice for the user and note if they got a double
user_one = random.randint( 1, 6)
user_two = random.randint( 1, 6)

if user_one == user_two:
    double_user = "yes"
# Update the user / computer points

