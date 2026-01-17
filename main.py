"""
Name: Turtle Race

Features:
- Uses the Python `turtle` module for UI, shapes, and visual game elements
- Implements random movement for unpredictable race results
- Uses functions to pass and return values
- Uses lists to store turtle objects and color data
- Implements loops and conditional logic for game flow
- Uses text input to receive user interaction
"""


import turtle as turtle_module
import random

screen = turtle_module.Screen()
t = turtle_module.Turtle()
t.hideturtle()
t.penup()
t.color("white")
screen.setup(width=500, height=500)
screen.title("Turtle Race Game")
screen.bgcolor("AliceBlue")

# Generate starting line
def starting_line(x):
    start_line = turtle_module.Turtle()
    start_line.hideturtle()
    start_line.color("red")
    start_line.penup()
    start_line.goto(x,250)
    start_line.setheading(270)
    start_line.pendown()
    start_line.pensize(2)
    start_line.forward(500)

# Generate finish line
def finishing_line(x):
    finish_line = turtle_module.Turtle()
    finish_line.hideturtle()
    finish_line.color("black")
    finish_line.penup()
    finish_line.goto(x,250)
    finish_line.setheading(270)
    finish_line.pendown()
    finish_line.pensize(2)
    finish_line.forward(500)

# Generate turtles
def generate_turtles(height):
    turtles = []
    colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet", "black", "grey"]
    position_y = 200
    position_x = -235

    for color in colors:
        turtle_ui = turtle_module.Turtle("turtle")
        turtles.append(turtle_ui)
        new_position = turtle_attributes(turtle_ui, color, position_x, position_y,height)
        position_y = new_position

    return turtles, colors

# Get turtle attributes
def turtle_attributes(turtle_obj, color, position_x, position_y, height):
    turtle_obj.penup()
    turtle_obj.color(color)
    turtle_obj.goto(position_x, position_y)
    return position_y - height

# Turtle random moves
def check_winner(turtles, move, colors, player_turtle):
    ranking = []
    placement = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]
    is_race_concluded = False

    while not is_race_concluded:
        for racing_turtle in turtles:
            racing_turtle.forward(random.choice(move))
            check_turtle_position(racing_turtle, ranking, colors)

        is_race_concluded = set(colors).issubset(set(ranking))
    display_winner(player_turtle, placement, ranking)

# Check turtle coordinates
def check_turtle_position(turtle, ranking):
    if turtle.xcor() > 230 and turtle.pencolor() not in ranking:
            ranking.append(turtle.pencolor())
    else:
        return


# Function to display UI Winner and ranking result
def display_winner(player_turtle, placement, ranking):
    winner_turtle = ranking[0]
    # display turtle Winner
    display_turtle_winner_text = turtle_module.Turtle()
    display_turtle_winner_text.color(winner_turtle)
    display_turtle_winner_text.hideturtle()
    display_turtle_winner_text.penup()
    display_turtle_winner_text.setpos(0, 30)

    # display player turtle
    display_player_text = turtle_module.Turtle()
    display_player_text.color(player_turtle)
    display_player_text.hideturtle()
    display_player_text.penup()
    display_player_text.setpos(0, 0)

    # display ranking text
    display_ranking_text = turtle_module.Turtle()
    display_ranking_text.hideturtle()
    display_ranking_text.penup()

    index = 0
    y = -50

    if winner_turtle == player_turtle:
        display_turtle_winner_text.write(f"Winner is {(winner_turtle).capitalize()}",align="center", font=("Arial", 24, "bold"))
        display_player_text.write(f"You Win, {player_turtle} is {placement[ranking.index(player_turtle)]} placed...", align="center", font=("Arial", 18, "bold"))
        for _ in ranking:
            display_ranking_text.sety(y)
            display_ranking_text.color(ranking[index])
            display_ranking_text.write(f"{placement[index]} = {ranking[index].capitalize()}", align="center",
                                  font=("Arial", 12, "bold"))
            index += 1
            new_y = y - 20
            y = new_y
    else:
        display_turtle_winner_text.write(f"Winner is {(winner_turtle).capitalize()}", align="center",
                                         font=("Arial", 24, "bold"))
        display_player_text.write(f"You Lose, {player_turtle} is {placement[ranking.index(player_turtle)]} placed...", align="center",
                                  font=("Arial", 18, "bold"))
        for x in ranking:
            display_ranking_text.sety(y)
            display_ranking_text.color(ranking[index])
            display_ranking_text.write(f"{placement[index]} = {ranking[index].capitalize()}", align="center",
                                  font=("Arial", 12, "bold"))
            index += 1
            new_y = y - 20
            y = new_y

# Check if player wants to play again
def play_again(retry):
    input_valid = False
    while not input_valid:

        try:
            retry_input = screen.textinput("Play again?", "Please type yes or no? (y/n)").lower()

            if retry_input in ("y","yes"):
                screen.clear()
                retry(True)
                input_valid = True
            elif retry_input in ("n","no"):
                turtle_module.bye()
                retry(False)
                input_valid = True
            else:
                print("Invalid input, please try again. ")
                input_valid = False
        except AttributeError:
            turtle_module.bye()
            print("Thank you for playing")

# Check if player input is valid
def player_input(colors):
    is_input_valid = False

    try:
        while not is_input_valid:
            # Player input
            chosen_bet = screen.textinput("Choose a Turtle?", "Type the color of the turtle: ").lower()

            if chosen_bet not in colors:
                print("Invalid input the color that you enter is not listed. Please try again.")
                is_input_valid = False
            elif chosen_bet in colors:
                return chosen_bet
            else:
                print("Invalid input the color that you enter is not listed. Please try again.")
                is_input_valid = False
    except AttributeError:
            turtle_module.bye()
            print("Thank you for playing")


# Function to display UI Player's Bet
def display_UI(chosen_color_turtle):
    # display text
    display_name_text = turtle_module.Turtle()
    display_name_text.hideturtle()
    display_name_text.penup()
    display_name_text.setpos(-210, 230)

    # display turtle text
    display_turtle_text = turtle_module.Turtle()
    display_turtle_text.color(chosen_color_turtle)
    display_turtle_text.hideturtle()
    display_turtle_text.penup()
    display_turtle_text.setpos(-90, 230)
    display_name_text.write(f"Player's Turtle: ", font=("Arial", 12, "bold"))
    display_turtle_text.write(f"{(chosen_color_turtle).capitalize()}", font=("Arial", 12, "bold"))

# Function to start the race
def start_race(chosen_turtle, list_of_turtles, colors, MOVE_SPEED, retry):
    t.clear()
    check_winner(list_of_turtles, MOVE_SPEED, colors, chosen_turtle)
    screen.ontimer(lambda: play_again(retry), 4000)

# Function for the countdown before the race starts
def countdown(chosen_turtle, list_of_turtles, colors, MOVE_SPEED, restart_game):
    t.clear()
    def timer(i):
        t.clear()
        if i == 0:
            t.color("yellow")
            t.write("GO!!!", align="center", font=("Arial", 48, "bold"))
            screen.ontimer(lambda: start_race(chosen_turtle, list_of_turtles, colors, MOVE_SPEED, restart_game), 500)
        else:
            if i == 3:
                t.color("red")
            elif i == 2:
                t.color("orange")
            elif i == 1:
                t.color("green")

            t.write(i, align="center", font=("Arial", 48, "bold"))
            screen.ontimer(lambda: timer(i - 1), 1000)
    timer(3)

# Logo Display
def display_logo():
    logo = turtle_module.Turtle()
    logo.hideturtle()
    logo.setheading(90)
    logo.penup()
    logo.showturtle()
    logo.setposition(0, 50)
    logo.shape("turtle")
    logo.color("tan")

    logo.shapesize(5, 5, 12)

    logo_name = turtle_module.Turtle()
    logo_name.hideturtle()
    logo_name.penup()
    logo_name.setposition(0, -100)
    logo_name.color("PaleGreen4")
    logo_name.write("Turtle Race", align="center", font=("Arial", 48, "bold"))

# Main process
def main(is_retry):
    START_X = -217
    FINISH_X = 223

    TRACK_HEIGHT = 50
    MOVE_SPEED = [1, 2, 3, 4, 5, 6, 8, 10, 12]

    if not is_retry:
        print("Thank you for playing")
        return

    display_logo()
    starting_line(START_X)
    finishing_line(FINISH_X)
    list_of_turtles, colors = generate_turtles(TRACK_HEIGHT)
    chosen_turtle = player_input(colors)
    display_UI(chosen_turtle)
    countdown(chosen_turtle,list_of_turtles, colors, MOVE_SPEED, main)


if __name__ == "__main__":
    main(True)

    screen.mainloop()
