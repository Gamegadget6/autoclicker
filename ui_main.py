import time
import threading
import tkinter as tk
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, Key
import sys

# Default Configurations
DEFAULT_DELAY = 0.1 # A safer default delay
MIN_DELAY = 0.001   # Absolute minimum to prevent system freezing
button = Button.left

# Safest Hotkeys (Using F-keys prevents accidental triggers when typing)
START_STOP_KEY = Key.f8
EXIT_KEY = Key.f9

class AutoClicker(threading.Thread):
    def __init__(self, delay, button):
        super().__init__()
        self.delay = delay
        self.button = button
        # Event objects are better than booleans + sleeping for optimization
        self.clicking_event = threading.Event() 
        self.active = True
        self.mouse = Controller()

    def start_clicking(self):
        self.clicking_event.set()

    def stop_clicking(self):
        self.clicking_event.clear()

    def exit(self):
        self.active = False
        self.clicking_event.set() # Unblock the wait() so the thread can close

    def run(self):
        while self.active:
            # wait() completely pauses the thread here, consuming 0% CPU while idle
            self.clicking_event.wait() 
            
            # Check active again in case wait() was unblocked by exit()
            if not self.active:
                break
                
            self.mouse.click(self.button)
            time.sleep(self.delay)

# UI Application Class
class AutoClickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoClicker Pro")
        self.root.geometry("320x250")
        self.root.resizable(False, False)
        # KEEP ON TOP: Crucial safety feature so you never lose the off switch window
        self.root.attributes('-topmost', True) 

        # Setup threading states
        self.clicker = AutoClicker(DEFAULT_DELAY, button)
        self.clicker.start()
        self.listener = None
        
        self.setup_ui()
        self.start_listening()

    def setup_ui(self):
        # Title Header
        tk.Label(self.root, text="AutoClicker Pro", font=("Arial", 16, "bold")).pack(pady=10)

        # Delay Input Field
        frame1 = tk.Frame(self.root)
        frame1.pack(pady=5)
        tk.Label(frame1, text="Click Delay (sec): ", font=("Arial", 10)).grid(row=0, column=0)
        self.delay_entry = tk.Entry(frame1, width=10, font=("Arial", 10))
        self.delay_entry.insert(0, str(DEFAULT_DELAY))
        self.delay_entry.grid(row=0, column=1)
        
        # Error text for bad inputs
        self.error_lbl = tk.Label(self.root, text="", fg="red", font=("Arial", 8))
        self.error_lbl.pack()

        # Hotkeys Information Display
        frame2 = tk.Frame(self.root)
        frame2.pack(pady=5)
        tk.Label(frame2, text="Start/Pause Hotkey:", font=("Arial", 10)).grid(row=0, column=0, sticky='w')
        tk.Label(frame2, text=" [F8] ", fg="blue", font=("Arial", 10, "bold")).grid(row=0, column=1, sticky='w')
        tk.Label(frame2, text="Exit App Hotkey:", font=("Arial", 10)).grid(row=1, column=0, sticky='w')
        tk.Label(frame2, text=" [F9] ", fg="red", font=("Arial", 10, "bold")).grid(row=1, column=1, sticky='w')

        # Live Status indicator
        self.status_lbl = tk.Label(self.root, text="Status: IDLE", font=("Arial", 14, "bold"), fg="dark orange")
        self.status_lbl.pack(pady=5)

    def on_press(self, k):
        if k == START_STOP_KEY:
            if self.clicker.clicking_event.is_set():
                self.clicker.stop_clicking()
                self.update_status_ui("Status: PAUSED", "dark orange")
            else:
                # INPUT VALIDATION: Ensure user doesn't crash PC with 0 or text delay
                try:
                    new_delay = float(self.delay_entry.get())
                    if new_delay < MIN_DELAY:
                        new_delay = MIN_DELAY
                        self.update_error_ui(f"Set to minimum allowed ({MIN_DELAY}s)")
                    else:
                        self.update_error_ui("") # Clear error label
                        
                    self.clicker.delay = new_delay
                    self.clicker.start_clicking()
                    self.update_status_ui("Status: CLICKING!!!", "green")
                    
                except ValueError:
                    self.update_error_ui("Invalid number! Using old delay.")
                    self.clicker.start_clicking()
                    self.update_status_ui("Status: CLICKING!!!", "green")
                
        elif k == EXIT_KEY:
            self.clicker.exit()
            self.update_status_ui("Status: EXITED", "red")
            self.root.after(1000, self.root.destroy) 
            return False 

    def update_status_ui(self, msg, color):
        self.root.after(0, lambda: self.status_lbl.config(text=msg, fg=color))
        
    def update_error_ui(self, msg):
        self.root.after(0, lambda: self.error_lbl.config(text=msg))

    def start_listening(self):
        self.listener = Listener(on_press=self.on_press)
        self.listener.start()

    def on_close(self):
        self.clicker.exit()
        self.root.destroy()
        sys.exit()

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoClickerApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()