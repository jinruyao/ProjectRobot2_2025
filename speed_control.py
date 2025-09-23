# Author: Yujin Nie
# Date: 22/9/25
# Sprint 3: Add speed control via Bluetooth.

from microbit import display, Image, sleep
import tinybit
import bluetooth

# Set up the Bluetooth UART service. This is the channel for sending/receiving data.
uart = bluetooth.uart

# Show a happy face on the micro:bit's LED matrix to indicate the program has started successfully
# and the device is ready to receive commands.
display.show(Image.HAPPY)

# Start an infinite loop to continuously check for incoming Bluetooth data.
while True:
    # Read all received data from the Bluetooth UART buffer.
    # The read_all() function is non-blocking, so the loop won't freeze.
    received_data = uart.read_all()

    # Check if any data has been received.
    if received_data:
        # Decode the received bytes into a UTF-8 string, then remove any leading/trailing whitespace.
        command = received_data.decode('utf-8').strip()
        # Print the received command to the console for debugging purposes.
        print(f"Received command: {command}")

        # The 'if/elif' structure checks the received command and executes the corresponding action.
        if command == "forward":
            tinybit.car_run(150)  # Drive the car forward at a speed of 150.
            display.show(Image.ARROW_S)  # Show a 'forward' arrow on the LED display.
        elif command == "backward":
            tinybit.car_back(150)  # Drive the car backward at a speed of 150.
            display.show(Image.ARROW_N)  # Show a 'backward' arrow.
        elif command == "left":
            tinybit.car_left(150)  # Turn the car left at a speed of 150.
            display.show(Image.ARROW_E)  # Show a 'left' arrow.
        elif command == "right":
            tinybit.car_right(150)  # Turn the car right at a speed of 150.
            display.show(Image.ARROW_W)  # Show a 'right' arrow.
        elif command == "spinleft":
            tinybit.car_spinleft(150)  # Spin the car to the left in place.
            display.show(Image.ARROW_E)  # Show a 'left' arrow.
        elif command == "spinright":
            tinybit.car_spinright(150)  # Spin the car to the right in place.
            display.show(Image.ARROW_W)  # Show a 'right' arrow.
        elif command == "stop":
            tinybit.car_stop()  # Stop the car completely.
            display.show(Image.NO)  # Show an 'X' symbol for stop.

        # -----------------------------
        # Added new speed control commands in this Sprint.
        # These commands control the left and right motors independently.
        # -----------------------------
        elif command == "turn_slow_right":
            tinybit.car_run(50, 0)  # Drive the left wheel at speed 50, right wheel at 0 to turn slowly right.
        elif command == "turn_slow_left":
            tinybit.car_run(0, 50)  # Drive the right wheel at speed 50, left wheel at 0 to turn slowly left.
        elif command == "go_fast":
            tinybit.car_run(200, 200)  # Drive both wheels at a high speed of 200.
        elif command == "go_slow":
            tinybit.car_run(50, 50)  # Drive both wheels at a low speed of 50.

        # If the command is not recognized, display a sad face to indicate an error.
        else:
            display.show(Image.SAD)

    # Add a short delay to prevent the loop from running too fast. This also saves power.
    sleep(100)