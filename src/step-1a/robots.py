from microbit import *

# This code runs on each of the four robots used in step 1.  Each one has a
# secret letter, which the players must find to put the robots in order, and
# find the code to unlock the fuel for step 2.

# Each robot requires a different input to get it to reveal it's letter.
# When this code first runs, the person setting up the challenge chooses which
# input is required on each robot, by pressing the A button.  Press B when the
# number of the robot is shown (1-4).  The robot is now ready for the game.

# To make it easy to identify the different robots, each one displays a
# different icon on its LEDs.
ROBOT_ICONS = {
    1: IconNames.HEART,
    2: IconNames.ANGRY,
    3: IconNames.HAPPY,
    4: IconNames.SAD,
}

# The amount of time to wait when displaying the letter
SHOW_LETTER_INTERVAL = 3000

# How frequently to check for input (milliseconds)
POLL_INTERVAL = 50

# Start by choosing which number robot we are.
choosing_role = True
role = 1

while choosing_role:
    basic.show_number(1)

    if input.button_is_pressed(Button.A):
        role += 1
        if role == 5: role = 1
    if input.button_is_pressed(Button.B):
        choosing_role = False

# The robot is now ready for the game.

# Wait for the correct input, then display the letter.
while True:
    basic.show_icon(ROBOT_ICONS[role])

    if role == 1 and input.button_is_pressed(Button.A) and input.button_is_pressed(Button.B):
        basic.show_string('E')
        pause(SHOW_LETTER_INTERVAL)
    elif role == 2 and input.is_gesture(Gesture.SCREEN_DOWN):
        basic.show_string('B')
        pause(SHOW_LETTER_INTERVAL)
    elif role == 3 and input.is_gesture(Gesture.SHAKE):
        basic.show_string('H')
        pause(SHOW_LETTER_INTERVAL)
    elif role == 4 and input.light_level() < 20:
        basic.show_string('G')
        pause(SHOW_LETTER_INTERVAL)
    
    pause(POLL_INTERVAL)

