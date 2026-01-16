from microbit import *
import radio

# For testing/fixing the game when running live if necessary!

POLL_INTERVAL = 50

level = 0
descriptions = ['Fuel', 'Battery', 'Step 3', 'Nav', 'Comms', 'Launch']
messages = ['Fuel GO', 'Battery GO', 'Step3 START', 'Nav GO', 'Comms GO', 'Launch GO']
radio.set_group(42)

while True:
    basic.show_string(descriptions[level])

    if input.button_is_pressed(Button.A):
        level += 1
        if level == len(descriptions): level = 0

    if input.button_is_pressed(Button.B):
        radio.on()
        radio.send_string(messages[level])
        radio.off()
        basic.show_icon(IconNames.YES)
        basic.pause(1000)
    
    basic.pause(POLL_INTERVAL)

