import tkinter as tk
from tkinter import font as tkfont, messagebox
import datetime
import time
import threading
import sys
import math

# ── Colour Palette ──────────────────────────────────────────────────────────
BG_COLOR      = "#0F1419"
ACCENT_BLUE   = "#00D4FF"
ACCENT_PURPLE = "#B833FF"
ACCENT_CYAN   = "#00F5FF"
TEXT_PRIMARY  = "#FFFFFF"
TEXT_SECONDARY= "#A0A0A0"
CARD_BG       = "#1A1F2E"
BUTTON_HOVER  = "#FF006E"
SUCCESS_GREEN = "#00D946"
WARN_ORANGE   = "#FF8C00"

# ── Sound helpers ────────────────────────────────────────────────────────────
if sys.platform == "win32":
    try:
        import winsound
        _HAS_WINSOUND = True
    except ImportError:
        _HAS_WINSOUND = False
else:
    _HAS_WINSOUND = False

try:
    import playsound as _playsound_mod
    _HAS_PLAYSOUND = True
except Exception:
    _HAS_PLAYSOUND = False


def play_alarm_sound():
    """Reliable cross-platform alarm: tries playsound → winsound → bell."""
    if _HAS_PLAYSOUND:
        try:
            _playsound_mod.playsound("alarm.mp3")
            return
        except Exception:
            pass
    if _HAS_WINSOUND:
        try:
            for _ in range(8):
                winsound.Beep(1200, 400)
                time.sleep(0.15)
            return
        except Exception:
            pass
    # Final fallback: Tk bell (always works)
    try:
        window.bell()
        messagebox.showinfo("⏰ ALARM", "Time to Wake Up!", parent=window)
    except Exception:
        print("ALARM: Time to Wake Up!")


# ── Global state ─────────────────────────────────────────────────────────────
alarm_active  = False
alarm_thread  = None

stopwatch_running = False
stopwatch_time    = 0

countdown_running = False
countdown_time    = 0


# ── Alarm logic ──────────────────────────────────────────────────────────────
def _alarm_worker(target_time: str):
    global alarm_active
    while alarm_active:
        time.sleep(0.5)
        if datetime.datetime.now().strftime("%H:%M:%S") == target_time:
            window.after(0, _trigger_alarm)
            alarm_active = False
            break


def _trigger_alarm():
    alarm_label.config(text="🔔  ALARM RINGING!", fg=BUTTON_HOVER)
    t = threading.Thread(target=play_alarm_sound, daemon=True)
    t.start()


def set_alarm():
    global alarm_active, alarm_thread
    h, m, s = hour.get().strip(), minute.get().strip(), second.get().strip()
    if not (h and m and s):
        alarm_label.config(text="Please enter HH  MM  SS", fg=WARN_ORANGE)
        return
    try:
        hv, mv, sv = int(h), int(m), int(s)
        if not (0 <= hv < 24 and 0 <= mv < 60 and 0 <= sv < 60):
            alarm_label.config(text="Invalid time! Use HH:MM:SS", fg=BUTTON_HOVER)
            return
        alarm_active = False          # stop any existing alarm thread
        alarm_time   = f"{hv:02d}:{mv:02d}:{sv:02d}"
        alarm_active = True
        alarm_label.config(text=f"✅  Alarm set for {alarm_time}", fg=SUCCESS_GREEN)
        alarm_thread = threading.Thread(target=_alarm_worker, args=(alarm_time,), daemon=True)
        alarm_thread.start()
    except ValueError:
        alarm_label.config(text="Enter valid numbers!", fg=BUTTON_HOVER)


def cancel_alarm():
    global alarm_active
    alarm_active = False
    alarm_label.config(text="Alarm cancelled", fg=TEXT_SECONDARY)


# ── Stopwatch ────────────────────────────────────────────────────────────────
def update_stopwatch():
    global stopwatch_time
    if stopwatch_running:
        stopwatch_time += 1
        h = stopwatch_time // 3600
        m = (stopwatch_time % 3600) // 60
        s = stopwatch_time % 60
        stopwatch_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")
        window.after(1000, update_stopwatch)


def toggle_stopwatch():
    global stopwatch_running
    if stopwatch_running:
        stopwatch_running = False
        sw_toggle_btn.config(text="START", bg=SUCCESS_GREEN)
    else:
        stopwatch_running = True
        sw_toggle_btn.config(text="PAUSE", bg=WARN_ORANGE)
        update_stopwatch()


def reset_stopwatch():
    global stopwatch_running, stopwatch_time
    stopwatch_running = False
    stopwatch_time    = 0
    sw_toggle_btn.config(text="START", bg=SUCCESS_GREEN)
    stopwatch_label.config(text="00:00:00")


# ── Countdown ────────────────────────────────────────────────────────────────
def update_countdown():
    global countdown_time, countdown_running
    if countdown_running and countdown_time > 0:
        countdown_time -= 1
        h = countdown_time // 3600
        m = (countdown_time % 3600) // 60
        s = countdown_time % 60
        countdown_label.config(text=f"{h:02d}:{m:02d}:{s:02d}", fg=ACCENT_CYAN)
        window.after(1000, update_countdown)
    elif countdown_running and countdown_time == 0:
        countdown_running = False
        countdown_label.config(text="00:00:00", fg=BUTTON_HOVER)
        cd_toggle_btn.config(text="START", bg=SUCCESS_GREEN)
        t = threading.Thread(target=play_alarm_sound, daemon=True)
        t.start()
        messagebox.showinfo("⏰ Countdown", "Countdown finished!", parent=window)


def set_countdown():
    global countdown_time, countdown_running
    try:
        h = int(cd_hour.get() or 0)
        m = int(cd_min.get() or 0)
        s = int(cd_sec.get() or 0)
        total = h * 3600 + m * 60 + s
        if total <= 0:
            return
        countdown_running = False
        countdown_time    = total
        hh = total // 3600; mm = (total % 3600) // 60; ss = total % 60
        countdown_label.config(text=f"{hh:02d}:{mm:02d}:{ss:02d}", fg=ACCENT_CYAN)
        cd_toggle_btn.config(text="START", bg=SUCCESS_GREEN)
    except ValueError:
        pass


def toggle_countdown():
    global countdown_running
    if countdown_time == 0:
        return
    if countdown_running:
        countdown_running = False
        cd_toggle_btn.config(text="START", bg=SUCCESS_GREEN)
    else:
        countdown_running = True
        cd_toggle_btn.config(text="PAUSE", bg=WARN_ORANGE)
        update_countdown()


def reset_countdown():
    global countdown_running, countdown_time
    countdown_running = False
    countdown_time    = 0
    countdown_label.config(text="00:00:00", fg=ACCENT_CYAN)
    cd_toggle_btn.config(text="START", bg=SUCCESS_GREEN)


# ── Button factory ───────────────────────────────────────────────────────────
def make_btn(parent, text, cmd, bg, width=None):
    kw = dict(text=text, command=cmd, bg=bg, fg=TEXT_PRIMARY,
              font=("Segoe UI", 11, "bold"), relief=tk.FLAT,
              padx=12, pady=8, cursor="hand2",
              activebackground=BUTTON_HOVER, activeforeground=TEXT_PRIMARY)
    if width:
        kw["width"] = width
    btn = tk.Button(parent, **kw)
    btn.bind("<Enter>", lambda e: btn.config(bg=BUTTON_HOVER))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


def make_entry(parent, var, w=5):
    return tk.Entry(parent, textvariable=var, width=w,
                    font=("Segoe UI", 13, "bold"),
                    bg="#2A3141", fg=ACCENT_CYAN,
                    insertbackground=ACCENT_CYAN,
                    relief=tk.FLAT, justify=tk.CENTER)


# ── Analog clock ─────────────────────────────────────────────────────────────
CLOCK_SIZE = 260
CX = CY = CLOCK_SIZE // 2
R  = CX - 10


def draw_clock():
    cc.delete("all")

    # Face
    cc.create_oval(CX-R, CY-R, CX+R, CY+R, fill=CARD_BG, outline=ACCENT_CYAN, width=3)

    # Hour markers & numbers
    for i in range(1, 13):
        angle = math.radians(i * 30 - 90)
        # tick
        x1 = CX + (R-5)  * math.cos(angle)
        y1 = CY + (R-5)  * math.sin(angle)
        x2 = CX + (R-18) * math.cos(angle)
        y2 = CY + (R-18) * math.sin(angle)
        cc.create_line(x1, y1, x2, y2, fill=ACCENT_CYAN, width=2)
        # number
        nx = CX + (R-32) * math.cos(angle)
        ny = CY + (R-32) * math.sin(angle)
        cc.create_text(nx, ny, text=str(i), fill=TEXT_SECONDARY,
                       font=("Segoe UI", 7, "bold"))

    # Minute ticks
    for i in range(60):
        if i % 5 == 0:
            continue
        angle = math.radians(i * 6 - 90)
        x1 = CX + (R-5)  * math.cos(angle)
        y1 = CY + (R-5)  * math.sin(angle)
        x2 = CX + (R-12) * math.cos(angle)
        y2 = CY + (R-12) * math.sin(angle)
        cc.create_line(x1, y1, x2, y2, fill="#334455", width=1)

    now = datetime.datetime.now()
    H, M, S = now.hour % 12, now.minute, now.second

    # Hour hand
    ha = math.radians((H*30 + M*0.5 + S*(0.5/60)) - 90)
    cc.create_line(CX, CY, CX+55*math.cos(ha), CY+55*math.sin(ha),
                   fill=ACCENT_CYAN, width=6, capstyle=tk.ROUND)

    # Minute hand
    ma = math.radians((M*6 + S*0.1) - 90)
    cc.create_line(CX, CY, CX+78*math.cos(ma), CY+78*math.sin(ma),
                   fill=ACCENT_PURPLE, width=4, capstyle=tk.ROUND)

    # Second hand
    sa = math.radians(S*6 - 90)
    cc.create_line(CX-12*math.cos(sa), CY-12*math.sin(sa),
                   CX+(R-22)*math.cos(sa), CY+(R-22)*math.sin(sa),
                   fill=BUTTON_HOVER, width=2)

    # AM/PM
    period = "AM" if now.hour < 12 else "PM"
    cc.create_text(CX, CY+38, text=period, fill=WARN_ORANGE,
                   font=("Segoe UI", 9, "bold"))

    # Centre dot
    cc.create_oval(CX-6, CY-6, CX+6, CY+6, fill=ACCENT_PURPLE, outline=ACCENT_BLUE)

    cc.after(1000, draw_clock)


# ── Date/Time display ────────────────────────────────────────────────────────
def update_datetime():
    now = datetime.datetime.now()
    date_lbl.config(text=now.strftime("📅  %d / %m / %Y"))
    time_lbl.config(text=now.strftime("🕐  %H : %M : %S"))
    window.after(1000, update_datetime)


# ═══════════════════════════════════════════════════════════════════════════
#  BUILD WINDOW
# ═══════════════════════════════════════════════════════════════════════════
WIN_W = 460

window = tk.Tk()
window.title("TIME MASTER")
window.geometry(f"{WIN_W}x860")
window.config(bg=BG_COLOR)
window.resizable(False, True)

# Scrollable canvas — NO scrollbar widget so there is no blank strip
outer_canvas = tk.Canvas(window, bg=BG_COLOR, highlightthickness=0, bd=0)
outer_canvas.pack(fill="both", expand=True)

scroll_frame = tk.Frame(outer_canvas, bg=BG_COLOR)

# Keep scroll_frame exactly as wide as the canvas
def _on_canvas_configure(event):
    outer_canvas.itemconfig(canvas_window_id, width=event.width)
    outer_canvas.configure(scrollregion=outer_canvas.bbox("all"))

canvas_window_id = outer_canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
outer_canvas.bind("<Configure>", _on_canvas_configure)

scroll_frame.bind("<Configure>",
    lambda e: outer_canvas.configure(scrollregion=outer_canvas.bbox("all")))

# Mousewheel scrolling
outer_canvas.bind_all("<MouseWheel>",
    lambda e: outer_canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

# Keyboard scrolling
window.bind("<Up>",   lambda e: outer_canvas.yview_scroll(-1, "units"))
window.bind("<Down>", lambda e: outer_canvas.yview_scroll(1,  "units"))


# ── Header ───────────────────────────────────────────────────────────────────
tk.Label(scroll_frame, text="⏱  TIME MASTER",
         font=("Segoe UI", 22, "bold"),
         bg=BG_COLOR, fg=ACCENT_CYAN).pack(pady=(12, 4))

# ── Analog Clock ─────────────────────────────────────────────────────────────
cc = tk.Canvas(scroll_frame, width=CLOCK_SIZE, height=CLOCK_SIZE,
               bg=BG_COLOR, highlightthickness=0)
cc.pack(pady=(0, 6))
draw_clock()

# ── Date / Time card ─────────────────────────────────────────────────────────
info = tk.Frame(scroll_frame, bg=CARD_BG)
info.pack(fill=tk.X, padx=16, pady=4)

date_lbl = tk.Label(info, text="", font=("Segoe UI", 12, "bold"),
                    bg=CARD_BG, fg=ACCENT_CYAN)
date_lbl.pack(pady=(8, 2))

time_lbl = tk.Label(info, text="", font=("Segoe UI", 15, "bold"),
                    bg=CARD_BG, fg=ACCENT_PURPLE)
time_lbl.pack(pady=(2, 8))

update_datetime()


# ── Alarm section ─────────────────────────────────────────────────────────────
def _section(parent, title):
    f = tk.LabelFrame(parent, text=f"  {title}  ",
                      font=("Segoe UI", 11, "bold"),
                      bg=CARD_BG, fg=ACCENT_BLUE,
                      padx=12, pady=10, bd=2, relief=tk.GROOVE)
    f.pack(fill=tk.X, padx=16, pady=6)
    return f


alm = _section(scroll_frame, "SET ALARM")

row0 = tk.Frame(alm, bg=CARD_BG)
row0.pack()

for col, lbl in enumerate(("HH", "MM", "SS")):
    tk.Label(row0, text=lbl, font=("Segoe UI", 9, "bold"),
             bg=CARD_BG, fg=TEXT_SECONDARY).grid(row=0, column=col, padx=14, pady=(0, 2))

hour   = tk.StringVar()
minute = tk.StringVar()
second = tk.StringVar()

for col, var in enumerate((hour, minute, second)):
    make_entry(row0, var).grid(row=1, column=col, padx=14, pady=4)

btn_row = tk.Frame(alm, bg=CARD_BG)
btn_row.pack(fill=tk.X, pady=(6, 2))

make_btn(btn_row, "SET ALARM",    set_alarm,    ACCENT_PURPLE).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))
make_btn(btn_row, "CANCEL",       cancel_alarm, BUTTON_HOVER ).pack(side=tk.LEFT, fill=tk.X, expand=True)

alarm_label = tk.Label(alm, text="", font=("Segoe UI", 10),
                       bg=CARD_BG, fg=SUCCESS_GREEN)
alarm_label.pack(pady=(2, 0))


# ── Stopwatch section ─────────────────────────────────────────────────────────
sw = _section(scroll_frame, "STOPWATCH")

stopwatch_label = tk.Label(sw, text="00:00:00",
                           font=("Courier New", 26, "bold"),
                           bg=CARD_BG, fg=ACCENT_CYAN)
stopwatch_label.pack(pady=6)

sw_btns = tk.Frame(sw, bg=CARD_BG)
sw_btns.pack(fill=tk.X)

sw_toggle_btn = make_btn(sw_btns, "START", toggle_stopwatch, SUCCESS_GREEN)
sw_toggle_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

make_btn(sw_btns, "RESET", reset_stopwatch, BUTTON_HOVER).pack(side=tk.LEFT, fill=tk.X, expand=True)


# ── Countdown section ─────────────────────────────────────────────────────────
cd = _section(scroll_frame, "COUNTDOWN TIMER")

cd_input = tk.Frame(cd, bg=CARD_BG)
cd_input.pack()

for col, lbl in enumerate(("HH", "MM", "SS")):
    tk.Label(cd_input, text=lbl, font=("Segoe UI", 9, "bold"),
             bg=CARD_BG, fg=TEXT_SECONDARY).grid(row=0, column=col, padx=14, pady=(0, 2))

cd_hour = tk.StringVar()
cd_min  = tk.StringVar()
cd_sec  = tk.StringVar()

for col, var in enumerate((cd_hour, cd_min, cd_sec)):
    make_entry(cd_input, var).grid(row=1, column=col, padx=14, pady=4)

make_btn(cd, "SET COUNTDOWN", set_countdown, ACCENT_BLUE).pack(fill=tk.X, pady=(6, 4))

countdown_label = tk.Label(cd, text="00:00:00",
                           font=("Courier New", 26, "bold"),
                           bg=CARD_BG, fg=ACCENT_CYAN)
countdown_label.pack(pady=4)

cd_btns = tk.Frame(cd, bg=CARD_BG)
cd_btns.pack(fill=tk.X)

cd_toggle_btn = make_btn(cd_btns, "START", toggle_countdown, SUCCESS_GREEN)
cd_toggle_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

make_btn(cd_btns, "RESET", reset_countdown, BUTTON_HOVER).pack(side=tk.LEFT, fill=tk.X, expand=True)

# Bottom padding — enough room so last row of buttons is always visible
tk.Frame(scroll_frame, bg=BG_COLOR, height=40).pack()

window.mainloop()