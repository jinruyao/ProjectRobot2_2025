# Author: Jinru YAO
# Date: 22/9/25
# Description: Implement basic Bluetooth connection and forward movement.

from microbit import display, Image, sleep
import tinybit
import bluetooth

# Set up the Bluetooth UART service to enable communication with a mobile app.
# This part replaces the old automatic or button-based loops.
uart = bluetooth.uart

# Display a happy face to indicate the robot is ready and listening for commands.
display.show(Image.HAPPY)

while True:
    # Continuously check for new data received over Bluetooth.
    received_data = uart.read_all()

    if received_data:
        # Decode the received bytes into a readable string.
        command = received_data.decode('utf-8').strip()
        print(f"Received command: {command}")

        # Based on the command, control the robot's movement.
        if command == "forward":
            tinybit.car_run(150)
            display.show(Image.ARROW_S)  # Show a 'forward' arrow
        elif command == "stop":
            tinybit.car_stop()
            display.show(Image.NO)  # Show a 'stop' symbol
        else:
            # Display a sad face for an unknown command.
            display.show(Image.SAD)

    # Add a small delay to prevent the loop from consuming too much power.
    sleep(100)