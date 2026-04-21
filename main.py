import turtle 
import pandas as pd 



screen = turtle.Screen()
screen.title("US State Name Guessing Game ")
image = "States_name_guessing_game/image.gif"
screen.addshape(image)
turtle.shape(image)
guessed_state = []




prompt = "Whats The State Name ?"


data_state = pd.read_csv("States_name_guessing_game/50_states.csv")
state_list = data_state.state.to_list()


while len(guessed_state) < 50 :


    answer_state = screen.textinput(title = f"{len(guessed_state)}/50 Guess The State"  , prompt = prompt).title()

    if answer_state == "Exit":
        missing_state = []
        for state in state_list : 
            if state not in guessed_state:
                missing_state.append(state)
        new_data = pd.DataFrame(missing_state)
        new_data.to_csv("State_missed_by_you.csv")
        
        break

    if answer_state in state_list : 
        guessed_state.append(answer_state)
        tim = turtle.Turtle()
        tim.hideturtle()
        tim.penup()
        state_coor = data_state [data_state.state == answer_state]
        tim.goto(state_coor.x.item() , state_coor.y.item())
        tim.write(answer_state)

screen.exitonclick()