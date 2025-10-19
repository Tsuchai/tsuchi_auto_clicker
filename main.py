import pyautogui
import time
import keyboard  # To detect key presses
import random  # To generate random delays
import threading  # To handle asynchronous behavior

# Global flag to track whether autoclicker is active
clicking = False
toggle_pressed = False

# Function to perform the clicking action
def perform_clicking(min_interval, max_interval):
    global clicking
    while True:
        if clicking:
            pyautogui.click()  # Perform the click
            interval = random.uniform(min_interval, max_interval)  # Random interval
            time.sleep(interval)  # Wait for the random interval
        else:
            time.sleep(0.1)  # If clicking is off, just wait a little before checking again

# Function to handle the key press for toggling autoclicker
def monitor_keypress():
    global clicking, toggle_pressed
    while True:
        if keyboard.is_pressed("up"):
            if not toggle_pressed:  # Respond only once per press
                toggle_pressed = True
                if clicking:
                    clicking = False
                    print("Autoclicker stopped!")
                else:
                    clicking = True
                    print("Autoclicker started!")
        else:
            toggle_pressed = False  # Reset the toggle when key is released
        time.sleep(0.1)  # Check periodically

# Main program
if __name__ == "__main__":
    # Set the range of random intervals between clicks
    min_delay = 4 # Minimum delay in seconds
    max_delay = 6   # Maximum delay in seconds

    print("Press the Up Arrow key to toggle the autoclicker on/off.")

    # Create and start the threads
    click_thread = threading.Thread(target=perform_clicking, args=(min_delay, max_delay))
    keypress_thread = threading.Thread(target=monitor_keypress)

    click_thread.start()
    keypress_thread.start()

    # Wait for threads to finish (they run indefinitely, so this won't end unless interrupted)
    click_thread.join()
    keypress_thread.join()
