import keyboard
import time

# Keys to ignore
excluded_keys = {'shift', 'ctrl', 'alt', 'enter', 'backspace', "up", "down", "left", "right"}

# Track last key and time
last_key = None
last_time = 0

def on_key(event):
    global last_key, last_time

    if event.event_type != 'down':
        return

    key = event.name
    current_time = time.time()

    if key in excluded_keys:
        last_key = None
        return

    if key == last_key and (current_time - last_time) < 0.15:
        keyboard.send('backspace')
        last_key = None  # Reset to avoid triple detection
    else:
        last_key = key
        last_time = current_time

keyboard.hook(on_key)
keyboard.wait()  # Keeps the script running