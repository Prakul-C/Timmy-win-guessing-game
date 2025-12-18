from turtle import Turtle,Screen
import random
screen = Screen()
screen.setup(500,400)
user_bet = screen.textinput(title = "Make your bet",prompt="Which turtle will win the race? Enter a color:")
colors = ['red','orange','yellow','green','blue','purple']
y_position = [100,70,40,10,-20,-50]
all_turtles = []
for i in range(6):
    tim= Turtle(shape="turtle")
    tim.penup()
    tim.color(colors[i])
    tim.goto(x=-230,y=-y_position[i])
    all_turtles.append(tim)

race_on = False
if user_bet:
    race_on = True

while race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")

        ran_distance = random.randint(0,10)
        turtle.fd(ran_distance)


screen.exitonclick()
