# ⏱ TIME MASTER

A feature-rich desktop clock application built with **Python** and **Tkinter**. It combines a live analog clock, digital date/time display, alarm, stopwatch, and countdown timer — all in a sleek dark cyberpunk UI.

---

## 📸 Preview

> A dark-themed window with a glowing cyan analog clock, purple/cyan digital time, and neon-colored control sections for alarm, stopwatch, and countdown.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🕐 Analog Clock | Smooth live clock with hour, minute, second hands + AM/PM |
| 📅 Digital Display | Live date and time updated every second |
| ⏰ Alarm | Set an alarm for any HH:MM:SS — rings with sound + popup |
| ⏱ Stopwatch | Start, pause, and reset a running stopwatch |
| ⏳ Countdown Timer | Set a countdown — fires alarm when it reaches zero |
| 🎨 Dark Neon UI | Cyberpunk color palette with hover effects on all buttons |
| 🖱 Scrollable Layout | Mouse wheel + arrow key scrolling, no blank side strips |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Tkinter (bundled with Python on Windows/macOS; on Linux install via `sudo apt install python3-tk`)

### Optional (for MP3 alarm sound)

```bash
pip install playsound
```

> If `playsound` is not installed, the app automatically falls back to Windows system beeps (`winsound`) or a popup dialog. **No crash, no silent failure.**

### Run the app

```bash
python time_master.py
```

---

## 🔔 Alarm Sound

The app looks for a file called `alarm.mp3` in the **same folder** as the script.

- If found and `playsound` is installed → plays the MP3
- If on Windows → uses `winsound.Beep` (built-in, no install needed)
- Otherwise → shows a popup dialog with a system bell

You can replace `alarm.mp3` with any MP3 file of your choice.

---

## 🗂 Project Structure

```
time_master/
│
├── time_master.py     # Main application (single file)
├── alarm.mp3          # (Optional) alarm sound file
└── README.md
```

---

## 🧠 Concepts Used

- `tkinter` — GUI framework
- `tkinter.Canvas` — analog clock drawing
- `threading` — background alarm worker (non-blocking)
- `datetime` — getting current time
- `math` — trigonometry for clock hands
- `window.after()` — Tkinter's safe timer loop

---

## 🛠 Customization

All colors are defined as constants at the top of the file:

```python
BG_COLOR      = "#0F1419"   # Window background
ACCENT_CYAN   = "#00F5FF"   # Clock face / headings
ACCENT_PURPLE = "#B833FF"   # Minute hand / time label
BUTTON_HOVER  = "#FF006E"   # Button hover / alarm ring color
SUCCESS_GREEN = "#00D946"   # Start buttons
WARN_ORANGE   = "#FF8C00"   # Pause / warning state
```

Change any hex code to restyle the entire app instantly.

---

## 📋 How to Use

**Alarm**
1. Type the hour (0–23), minute (0–59), and second (0–59) into the HH MM SS boxes
2. Click **SET ALARM** — a confirmation message appears
3. Click **CANCEL** any time to stop it before it fires

**Stopwatch**
1. Click **START** to begin counting
2. Click **PAUSE** to freeze the timer
3. Click **RESET** to return to 00:00:00

**Countdown**
1. Enter your desired duration in HH MM SS
2. Click **SET COUNTDOWN** — the display updates to your value
3. Click **START** — it counts down and rings at zero
4. Click **RESET** to clear it

---

## 📄 License

This project is open source and free to use under the [MIT License](LICENSE).

---

## 🙌 Contributing

Pull requests are welcome! Feel free to open an issue for bug reports or feature suggestions.
