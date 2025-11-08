import keyboard
import time

# Keys to ignore from double detection
excluded_keys = {'shift', 'ctrl', 'alt', 'enter', 'backspace'}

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

    # If double press detected, block the second one
    if key == last_key and (current_time - last_time) < 0.3:
        keyboard.block_key(key)
        return
    else:
        print('lol')
        # Unblock the key in case it was previously