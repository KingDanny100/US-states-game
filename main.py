import turtle, pandas

screen = turtle.Screen()
screen.title("US States Game")
image = "./Us_states/blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
states_data = pandas.read_csv("./Us_states/50_states.csv")
states_list = states_data["state"].to_list()
correct_guess = 0

while correct_guess < 50:
    answer_state = screen.textinput(title=f"{correct_guess}/ 50: Guess The State", prompt="What's another state name? ").title()

    if answer_state in states_list:
        new_turtle = turtle.Turtle()
        new_turtle.hideturtle()
        new_turtle.penup()
        state_coord = states_data[states_data["state"] == answer_state]
        new_turtle.goto(state_coord.x.item(), state_coord.y.item())
        new_turtle.write(answer_state,align="center")
        correct_guess += 1
    
  

        

screen.exitonclick()

