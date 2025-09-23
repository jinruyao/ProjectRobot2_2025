# Author: Jinru YAO
# Date: 22/9/25
# Descriptiom: Integrate path control functions via Bluetooth.

# Import necessary libraries from micro:bit and tinybit.
from microbit import display, Image, sleep
import tinybit
import bluetooth

# Set up the Bluetooth UART service. This is the channel for sending/receiving data.
uart = bluetooth.uart

# Show a happy face on the micro:bit's LED matrix to indicate the program has started successfully
# and the device is ready to receive commands.
display.show(Image.HAPPY)

show_vertical_line = Image("00900:00900:00900:00900:00900")
show_horizontal_line = Image("00000:00000:99999:00000:00000")
show_O = Image("09990:90009:90009:90009:09990")
show_triangle = Image("00900:09090:99999:00000:00000")


# Function to run along a vertical line trajectory.
def run_vertical_line():
    # Display the corresponding image for the path.
    display.show(show_vertical_line)
    sleep(1000)
    # Execute the movement commands for this path.
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_stop()


# Function to run along a horizontal line trajectory.
def run_horizontal_line():
    # Display the corresponding image for the path.
    display.show(show_horizontal_line)
    sleep(1000)
    # Execute the movement commands for this path.
    tinybit.car_spinleft(160)
    sleep(400)
    tinybit.car_run(80)
    sleep(1500)
    tinybit.car_stop()


# Function to run along an 'O' trajectory.
def run_O():
    # Display the corresponding image for the path.
    display.show(show_O)
    sleep(1000)
    # Execute the movement commands for this path.
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_spinright(120)
    sleep(400)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_spinright(120)
    sleep(400)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_spinright(120)
    sleep(400)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_stop()


# Function to run along a triangle trajectory.
def run_triangle():
    # Display the corresponding image for the path.
    display.show(show_triangle)
    sleep(1000)
    # Execute the movement commands for this path.
    tinybit.car_spinright(60)
    sleep(400)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_spinright(60)
    sleep(500)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_spinright(220)
    sleep(500)
    tinybit.car_run(80)
    sleep(1000)
    tinybit.car_stop()


# -----------------------------
# Main control loop - integrates all functionalities from previous Sprints.
# This loop checks for incoming Bluetooth commands and executes the appropriate function.
# -----------------------------
while True:
    received_data = uart.read_all()

    if received_data:
        command = received_data.decode('utf-8').strip()
        print(f"Received command: {command}")

        if command == "forward":
            tinybit.car_run(150)
            display.show(Image.ARROW_S)
        elif command == "backward":
            tinybit.car_back(150)
            display.show(Image.ARROW_N)
        elif command == "left":
            tinybit.car_left(150)
            display.show(Image.ARROW_E)
        elif command == "right":
            tinybit.car_right(150)
            display.show(Image.ARROW_W)
        elif command == "spinleft":
            tinybit.car_spinleft(150)
            display.show(Image.ARROW_E)
        elif command == "spinright":
            tinybit.car_spinright(150)
            display.show(Image.ARROW_W)
        elif command == "stop":
            tinybit.car_stop()
            display.show(Image.NO)
        elif command == "turn_slow_right":
            tinybit.car_run(50, 0)
        elif command == "turn_slow_left":
            tinybit.car_run(0, 50)
        elif command == "go_fast":
            tinybit.car_run(200, 200)
        elif command == "go_slow":
            tinybit.car_run(50, 50)

        # -----------------------------
        # Added new path control commands that call the functions.
        # These commands trigger the pre-programmed movement sequences.
        # -----------------------------
        elif command == "run_vertical_line":
            run_vertical_line()
        elif command == "run_horizontal_line":
            run_horizontal_line()
        elif command == "run_O":
            run_O()
        elif command == "run_triangle":
            run_triangle()

        # If the command is not recognized, display a sad face.
        else:
            display.show(Image.SAD)

    # Add a short delay to prevent the loop from running too fast. This also saves power.
    sleep(100)