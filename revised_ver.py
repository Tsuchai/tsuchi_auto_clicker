import pyautogui
import time
import random
import threading
from pynput import keyboard  # <-- NEW LIBRARY for reliable cross-platform key listening

# Global flag to track whether autoclicker is active
clicking = False


# Function to perform the clicking action (UNCHANGED - pyautogui works fine)
def perform_clicking(min_interval, max_interval):
    global clicking
    while True:
        if clicking:
            pyautogui.click()  # Perform the click
            interval = random.uniform(min_interval, max_interval)  # Random interval
            time.sleep(interval)  # Wait for the random interval
        else:
            time.sleep(0.1)  # If clicking is off, just wait a little before checking again


# Function to handle the key press for toggling autoclicker (REPLACED with pynput)
def on_press(key):
    global clicking
    try:
        # Check if the pressed key is the Up Arrow
        if key == keyboard.Key.up:
            if clicking:
                clicking = False
                print("Autoclicker stopped!")
            else:
                clicking = True
                print("Autoclicker started!")
    except AttributeError:
        # Ignore keys that don't have a `.char` attribute (like shift, ctrl, etc.)
        pass


# Main program
if __name__ == "__main__":
    # Set the range of random intervals between clicks
    min_delay = 4  # Minimum delay in seconds
    max_delay = 6  # Maximum delay in seconds

    print("Press the Up Arrow key to toggle the autoclicker on/off.")
    print("Press Ctrl+C in the console to exit the program.")

    # Create and start the threads
    click_thread = threading.Thread(target=perform_clicking, args=(min_delay, max_delay))

    # Create the pynput keyboard listener thread
    listener = keyboard.Listener(on_press=on_press)

    click_thread.start()
    listener.start()  # Start the pynput listener

    # Wait for threads to finish
    try:
        click_thread.join()
        listener.join()
    except KeyboardInterrupt:
        # This allows stopping the script by pressing Ctrl+C in the console
        print("\nProgram interrupted. Exiting...")
        # Clean up threads if necessary (pynput's listener handles its own shutdown logic)
        listener.stop()