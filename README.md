# AutoClicker Pro 🖱️

A lightweight, safe, and open-source AutoClicker built with Python and Tkinter. This tool allows you to automate repetitive mouse clicking with customizable delays and reliable, system-wide hotkeys.

## ✨ Features

- **Simple Graphical UI:** No terminal commands needed. Configure everything in a clean, straightforward window.
- **Always on Top:** The UI securely floats above games and browsers so you never lose track of the "off" switch.
- **Zero-CPU Idle State:** Optimized using `threading.Events()` to ensure the program consumes 0% of your CPU when paused.
- **Safety Limits:** Built-in safeguards prevent you from accidentally setting the delay so low that it freezes your machine.

## 🚀 Download & Installation

You don't need Python installed to use this!

1. Go to the [Releases page](../../releases/latest).
2. Download the `ui_main.exe` file.
3. Place it anywhere on your PC (like your Desktop) and double-click to run!

_(Note: Since this is an indie open-source app, Windows Defender or your antivirus might show a "Windows protected your PC" blue screen. Just click **More info** and then **Run anyway**)._

## ⌨️ How to Use (Hotkeys)

The hotkeys are placed on the Function keys to prevent accidentally triggering the clicker while typing normally.

- **`F8`** : Start or Pause the AutoClicker
- **`F9`** : Instantly stop the program and exit the app

## 🛠️ For Developers (Building from Source)

If you want to read the code, modify it, or build the executable yourself:

**1. Clone the repo and install requirements:**

```bash
git clone https://github.com/Gamegadget6/autoclicker.git
cd autoclicker
pip install -r requirements.txt
```

**2. Run the script raw:**

```bash
python ui_main.py
```

**3. Build your own .exe (using PyInstaller):**

```bash
python -m PyInstaller --clean --onefile --noconsole ui_main.py
```

## 📜 License

This project is open-source and available under the strictly permissive [MIT License](LICENSE).
