import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
screen.bgpic("blank_states_img.gif")

data = pandas.read_csv("50_states.csv")
states_list = data["state"].tolist()

guessed_states = []
while len(guessed_states) < len(states_list):
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct", prompt="What is another state's name?").title()
    #print(answer_state)

    if answer_state == "Exit":
        # missing_states = []
        # for state in states_list:
        #     if state not in guessed_states:
        #         missing_states.append(state)
        missing_states = [state for state in guessed_states if state not in states_list]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break

    if answer_state in states_list and answer_state not in guessed_states:
        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data["state"] == answer_state]
        t.goto(state_data["x"].item(), state_data["y"].item())
        t.write(state_data["state"].item())

