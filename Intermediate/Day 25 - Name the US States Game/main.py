import turtle
import pandas

RELATIVE_PATH = "Intermediate/Day 25 - Name the US States Game/"

def write_state_name(state, x, y):
    text = turtle.Turtle()
    text.color("black")
    text.penup()
    text.hideturtle()
    text.goto(x, y)
    text.write(state, align="center", font=("Courier", 11, "normal"))

def save_missing_states(guessed_states, data_file):
    missing_states = data_file[~data_file["state"].isin(guessed_states)]
    missing_states["state"].to_csv(RELATIVE_PATH+"missing_states_to_learn.csv")

screen = turtle.Screen()
screen.title("U.S. States Game")
image = RELATIVE_PATH + "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data_file = pandas.read_csv(RELATIVE_PATH+"50_states.csv")

guessed_states = []
while len(guessed_states) < 50:
    if len(guessed_states) == 0:
        input_title = "Guess the State"
    else:
        input_title = f"{len(guessed_states)}/50 States Correct"

    answer_state = screen.textinput(title=input_title, prompt="What's another state's name?")

    if answer_state is None:
        save_missing_states(guessed_states=guessed_states, data_file=data_file)
        break  # User hit Cancel

    answer_state = answer_state.title().strip()
    if answer_state == "Exit":
        save_missing_states(guessed_states=guessed_states, data_file=data_file)

    state_data = data_file[data_file["state"] == answer_state]
    
    if not state_data.empty:
        write_state_name(
            answer_state, 
            state_data["x"].item(), 
            state_data["y"].item())
        guessed_states.append(answer_state)
    else:
        pass
