import tkinter as tk
from tkinter import ttk
import platform
import psutil
import subprocess
import random
import time
import socket

# ==========================================================
# FREE RAM PRO MAX ULTRA MEGA EDITION
# Completely harmless. Completely stupid.
# ==========================================================

root = tk.Tk()
root.title("FREE RAM PRO MAX ULTRA")

# TRUE FULLSCREEN
root.attributes("-fullscreen", True)
root.configure(bg="black")

# ESC exits
root.bind("<Escape>", lambda event: root.destroy())

# F11 toggles fullscreen
fullscreen = True

def toggle_fullscreen(event=None):
    global fullscreen
    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)

root.bind("<F11>", toggle_fullscreen)


# ==========================================================
# COLORS
# ==========================================================

COLORS = [
    "red",
    "lime",
    "cyan",
    "yellow",
    "magenta",
    "orange",
    "white"
]


# ==========================================================
# HELPERS
# ==========================================================

def gb(value):
    return round(value / (1024 ** 3), 2)


def run_command(command):
    try:
        result = subprocess.check_output(
            command,
            shell=True,
            text=True,
            stderr=subprocess.DEVNULL
        )
        return result.strip()
    except:
        return ""


# ==========================================================
# GET REAL CPU
# ==========================================================

def get_cpu():

    # PowerShell is more reliable on modern Windows
    result = run_command(
        'powershell -NoProfile -Command '
        '"(Get-CimInstance Win32_Processor).Name"'
    )

    if result:
        return result.splitlines()[0].strip()

    result = platform.processor()

    if result:
        return result

    return "MYSTERY PROCESSOR FROM THE DEPTHS"


# ==========================================================
# GET REAL GPU
# ==========================================================

def get_gpu():

    # NVIDIA first
    try:
        result = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name",
                "--format=csv,noheader"
            ],
            text=True,
            stderr=subprocess.DEVNULL
        ).strip()

        if result:
            return result.splitlines()[0]

    except:
        pass

    # Windows fallback
    result = run_command(
        'powershell -NoProfile -Command '
        '"(Get-CimInstance Win32_VideoController).Name"'
    )

    if result:
        lines = [
            x.strip()
            for x in result.splitlines()
            if x.strip()
        ]

        if lines:
            return " / ".join(lines)

    return "GPU HIDING FROM THE AUTHORITIES"


# ==========================================================
# REAL SYSTEM INFORMATION
# ==========================================================

CPU = get_cpu()
GPU = get_gpu()

RAM = psutil.virtual_memory()

RAM_TOTAL = gb(RAM.total)
RAM_USED = gb(RAM.used)

DISK = psutil.disk_usage("C:\\")

DISK_TOTAL = gb(DISK.total)
DISK_FREE = gb(DISK.free)

CPU_THREADS = psutil.cpu_count(logical=True)
CPU_CORES = psutil.cpu_count(logical=False)

HOSTNAME = socket.gethostname()

OS_NAME = f"{platform.system()} {platform.release()}"


# ==========================================================
# TOP TITLE
# ==========================================================

title = tk.Label(
    root,
    text="💾 FREE RAM PRO MAX ULTRA 💾",
    font=("Comic Sans MS", 36, "bold"),
    fg="lime",
    bg="black"
)

title.pack(pady=(15, 2))


subtitle = tk.Label(
    root,
    text="DOWNLOAD MORE RAM • 100% LEGIT • TRUST ME BRO",
    font=("Comic Sans MS", 16, "bold"),
    fg="yellow",
    bg="black"
)

subtitle.pack()


# ==========================================================
# BIG BUTTON
# ==========================================================

button = tk.Button(
    root,
    text="🔥 DOWNLOAD FREE RAM 🔥",
    font=("Comic Sans MS", 28, "bold"),
    bg="red",
    fg="white",
    activebackground="lime",
    activeforeground="black",
    padx=70,
    pady=15,
    cursor="hand2"
)

button.pack(pady=15)


# ==========================================================
# REAL SPECS
# ==========================================================

spec_frame = tk.Frame(
    root,
    bg="#111111",
    bd=2,
    relief="ridge"
)

spec_frame.pack(
    fill="x",
    padx=30,
    pady=5
)


spec_text = f"""
PC NAME: {HOSTNAME}

CPU: {CPU}
GPU: {GPU}

RAM: {RAM_USED} GB / {RAM_TOTAL} GB

CPU CORES: {CPU_CORES}
CPU THREADS: {CPU_THREADS}

DISK: {DISK_FREE} GB FREE / {DISK_TOTAL} GB TOTAL

OS: {OS_NAME}
"""


spec_label = tk.Label(
    spec_frame,
    text=spec_text,
    justify="left",
    font=("Consolas", 11),
    fg="white",
    bg="#111111"
)

spec_label.pack(
    anchor="w",
    padx=15,
    pady=5
)


# ==========================================================
# LIVE STATS
# ==========================================================

live_label = tk.Label(
    root,
    text="",
    font=("Consolas", 13, "bold"),
    fg="cyan",
    bg="black"
)

live_label.pack(pady=4)


def update_stats():

    ram = psutil.virtual_memory()
    cpu = psutil.cpu_percent()

    live_label.config(
        text=
        f"CPU: {cpu}%   |   "
        f"RAM: {ram.percent}%   |   "
        f"RAM AVAILABLE: {gb(ram.available)} GB"
    )

    root.after(1000, update_stats)


update_stats()


# ==========================================================
# TERMINAL
# ==========================================================

terminal = tk.Text(
    root,
    bg="black",
    fg="lime",
    insertbackground="white",
    font=("Consolas", 11),
    height=15,
    bd=2,
    relief="sunken"
)

terminal.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=8
)


def log(text=""):
    terminal.insert(tk.END, text + "\n")
    terminal.see(tk.END)


# ==========================================================
# PROGRESS
# ==========================================================

progress = ttk.Progressbar(
    root,
    maximum=100,
    length=1000
)

progress.pack(pady=5)


status = tk.Label(
    root,
    text="STATUS: READY TO COMMIT TECHNOLOGICAL NONSENSE",
    font=("Comic Sans MS", 14, "bold"),
    fg="yellow",
    bg="black"
)

status.pack(pady=(2, 8))


# ==========================================================
# HARDWARE ROASTS
# ==========================================================

def hardware_roasts():

    roasts = []

    ram = psutil.virtual_memory()
    cpu_usage = psutil.cpu_percent(interval=0.2)

    if RAM_TOTAL <= 8:

        roasts.append(
            f"{RAM_TOTAL} GB RAM detected."
        )

        roasts.append(
            "Chrome has begun licking its lips."
        )

    elif RAM_TOTAL <= 16:

        roasts.append(
            f"{RAM_TOTAL} GB RAM detected."
        )

        roasts.append(
            "Decent. The computer may survive."
        )

    elif RAM_TOTAL <= 32:

        roasts.append(
            f"{RAM_TOTAL} GB RAM detected."
        )

        roasts.append(
            "Bro thinks he's running NASA."
        )

    else:

        roasts.append(
            f"{RAM_TOTAL} GB RAM detected."
        )

        roasts.append(
            "WHAT ARE YOU HOSTING? THE ENTIRE INTERNET?"
        )


    if ram.percent > 80:

        roasts.append(
            f"RAM usage is {ram.percent}%."
        )

        roasts.append(
            "YOUR RAM IS FIGHTING FOR ITS LIFE."
        )

    elif ram.percent > 50:

        roasts.append(
            f"RAM usage is {ram.percent}%."
        )

        roasts.append(
            "Chrome is probably eating good tonight."
        )

    else:

        roasts.append(
            f"RAM usage is {ram.percent}%."
        )

        roasts.append(
            "Suspiciously healthy."
        )


    if cpu_usage > 80:

        roasts.append(
            f"CPU usage: {cpu_usage}%."
        )

        roasts.append(
            "CPU REQUESTING WORKER'S RIGHTS."
        )

    else:

        roasts.append(
            f"CPU usage: {cpu_usage}%."
        )

        roasts.append(
            "CPU currently chilling."
        )


    if DISK_FREE < 20:

        roasts.append(
            f"ONLY {DISK_FREE} GB STORAGE LEFT."
        )

        roasts.append(
            "DELETE SOMETHING BRO 😭"
        )

    return roasts


# ==========================================================
# RANDOM ABSOLUTE SLOP
# ==========================================================

MESSAGES = [

    "Locating RAM physically...",

    "RAM located somewhere inside the rectangle.",

    "Downloading additional DIMM slots...",

    "Extracting CPU.zip...",

    "Connecting GPU to emotional support hotline...",

    "Checking CPU oil...",

    "CPU oil level: probably fine.",

    "Checking RAM fluid...",

    "RAM fluid dangerously low.",

    "Refilling RAM fluid...",

    "RAM fluid now MAXIMUM.",

    "Installing RGB into motherboard...",

    "RGB installed. +800 imaginary FPS.",

    "Downloading thermal paste...",

    "Applying thermal paste through WiFi...",

    "Thermal paste rejected connection.",

    "Searching System32 for spare RAM...",

    "System32 asked us to leave.",

    "Contacting Microsoft RAM Department...",

    "Microsoft blocked our number.",

    "Calling NVIDIA...",

    "NVIDIA requested $2,499.",

    "Searching Temu for RTX 7090...",

    "RTX 7090 FOUND: 3.7 KWD.",

    "Reviews: 'exploded instantly' ★★★★★",

    "Increasing monitor horsepower...",

    "Monitor now produces 14 horsepower.",

    "Connecting motherboard to blockchain...",

    "Mining RAMCoin...",

    "RAMCoin earned: 0.00000000004",

    "Downloading Bluetooth Ethernet...",

    "Converting HDMI into gasoline...",

    "Scanning nearby pigeons...",

    "3 pigeons detected.",

    "One pigeon has administrator privileges.",

    "Attempting to revoke pigeon privileges...",

    "ACCESS DENIED BY PIGEON.",

    "Downloading gamer skill...",

    "ERROR: compatible hardware not found.",

    "Overclocking chair...",

    "CHAIR CLOCK SPEED: 7.8GHz",

    "Installing liquid cooling in mouse...",

    "Mouse temperature reduced by 0 degrees.",

    "Downloading DDR69 RAM...",

    "DDR69 compatibility confirmed by some guy.",

    "Connecting to NASA...",

    "NASA disconnected immediately.",

    "Trying McDonald's WiFi instead...",

    "Connection successful.",

    "Installing Windows 98 DLC...",

    "Windows 98 DLC requires Battle Pass.",

    "Checking GPU feelings...",

    "GPU reports: 'leave me alone'.",

    "Ignoring GPU.",

    "Downloading additional CPU cylinders...",

    "CPU now has 12 cylinders.",

    "Adding turbocharger to SSD...",

    "SSD now goes PSHHHHH.",

    "Scanning homework folder...",

    "Homework folder suspiciously empty.",

    "Checking browser history...",

    "OH MY GOD.",

    "Closing browser history immediately.",

    "Deleting skill issue...",

    "ERROR: skill issue is protected by Windows.",

    "Installing CommonSense.dll...",

    "ERROR 404: CommonSense.dll missing.",

    "Downloading 128GB of premium RAM...",

    "Package delivery method: WiFi.",

    "Please do not turn off refrigerator.",

]


def random_ip():

    return ".".join(
        str(random.randint(1, 255))
        for _ in range(4)
    )


# ==========================================================
# GOOFY POPUP WINDOW
# ==========================================================

def dumb_window():

    win = tk.Toplevel(root)

    win.geometry(
        f"350x150+"
        f"{random.randint(50, 1000)}+"
        f"{random.randint(50, 600)}"
    )

    color = random.choice(COLORS)

    win.configure(bg=color)

    texts = [

        "YOUR RAM ESCAPED",

        "CPU HAS UNIONIZED",

        "GPU NEEDS THERAPY",

        "SYSTEM GO BRRRRR",

        "RAM FLUID LOW",

        "PIGEON HAS ROOT ACCESS",

        "WINDOWS DETECTED WINDOWS",

        "ERROR: TOO MUCH COMPUTER",

        "MOUSE OVERHEATING",

        "KEYBOARD HAS 3 HP LEFT",

        "DOWNLOAD MORE DESK",

        "PC STATUS: COOKED",

        "PLEASE INSERT 4 LITERS OF RAM",

        "YOUR LAPTOP CONTAINS A LAPTOP",

    ]

    label = tk.Label(
        win,
        text=random.choice(texts),
        font=("Comic Sans MS", 18, "bold"),
        bg=color
    )

    label.pack(expand=True)

    win.after(
        random.randint(1200, 2500),
        win.destroy
    )


# ==========================================================
# FAKE HACKER SPAM
# ==========================================================

def hacker_spam():

    for _ in range(25):

        log(
            f"[{random.randint(1000, 9999)}] "
            f"SERVER={random_ip()} "
            f"PORT={random.randint(1000,9999)} "
            f"RAM={random.randint(4,512)}GB "
            f"STATUS=ABSOLUTELY_COOKED"
        )


# ==========================================================
# MATRIX NONSENSE
# ==========================================================

def matrix_slop():

    characters = "01ABCDEF#$%@!RAMCPUFREELOL"

    for _ in range(10):

        line = "".join(
            random.choice(characters)
            for _ in range(100)
        )

        log(line)


# ==========================================================
# COLOR CHAOS
# ==========================================================

def color_flash():

    title.config(
        fg=random.choice(COLORS)
    )

    status.config(
        fg=random.choice(COLORS)
    )


# ==========================================================
# MAIN CHAOS
# ==========================================================

running = False
progress_value = 0


def start_download():

    global running
    global progress_value

    if running:
        return

    running = True
    progress_value = 0

    button.config(
        state="disabled",
        text="RAM IS CURRENTLY IN TRANSIT"
    )

    terminal.delete(
        "1.0",
        tk.END
    )

    progress["value"] = 0

    log("FREE RAM PRO MAX ULTRA v69.420")
    log("==========================================")
    log("")
    log("SCANNING ACTUAL COMPUTER...")
    log("")

    log(f"PC NAME: {HOSTNAME}")
    log(f"CPU: {CPU}")
    log(f"GPU: {GPU}")
    log(f"RAM: {RAM_TOTAL} GB")
    log(f"OS: {OS_NAME}")

    log("")
    log("PROFESSIONAL DIAGNOSIS:")
    log("")

    for roast in hardware_roasts():
        log(">> " + roast)

    log("")
    log("BEGINNING COMPLETELY LEGIT RAM DOWNLOAD...")
    log("")

    root.after(
        1000,
        advance_download
    )


def advance_download():

    global progress_value
    global running

    if not running:
        return

    progress_value += 1

    progress["value"] = progress_value

    status.config(
        text=f"DOWNLOADING RAM: {progress_value}%"
    )

    if progress_value % 2 == 0:

        log(
            random.choice(MESSAGES)
        )

    if progress_value % 10 == 0:

        log(
            f"> CONNECTED TO {random_ip()} "
            f"DOWNLOADING {random.randint(4,999)} MB RAM"
        )

    if progress_value == 15:

        dumb_window()

    if progress_value == 25:

        hacker_spam()

    if progress_value == 35:

        dumb_window()
        dumb_window()

    if progress_value == 45:

        matrix_slop()

    if progress_value == 50:

        log("")
        log("==========================================")
        log("50% COMPLETE")
        log("")
        log("COMPUTER HAS NOT EXPLODED.")
        log("THIS IS EXCELLENT NEWS.")
        log("==========================================")
        log("")

    if progress_value == 60:

        color_flash()
        dumb_window()

    if progress_value == 70:

        log("")
        log("CRITICAL WARNING:")
        log("")
        log("RAM IS ACTUALLY PHYSICAL HARDWARE.")
        log("")
        log("IGNORING WARNING.")
        log("")

    if progress_value == 80:

        dumb_window()
        dumb_window()
        dumb_window()

    if progress_value == 90:

        log("")
        log("INSTALLING RAM DIRECTLY INTO INTERNET EXPLORER...")
        log("")

    if progress_value >= 100:

        finish_download()
        return

    delay = random.randint(25, 80)

    root.after(
        delay,
        advance_download
    )


# ==========================================================
# FINAL RESULT
# ==========================================================

def finish_download():

    global running

    progress["value"] = 100

    status.config(
        text="INSTALLING DOWNLOADED RAM...",
        fg="orange"
    )

    log("")
    log("==========================================")
    log("RAM DOWNLOAD COMPLETE")
    log("==========================================")
    log("")
    log("VERIFYING PHYSICAL RAM INSTALLATION...")
    log("")

    root.after(
        1500,
        verify_ram
    )


def verify_ram():

    global running

    real_ram_after = gb(
        psutil.virtual_memory().total
    )

    log(f"RAM BEFORE: {RAM_TOTAL} GB")
    log(f"RAM AFTER:  {real_ram_after} GB")

    log("")
    log("==========================================")
    log("")
    log("RAM INSTALLED:")
    log("")
    log("                 +0 GB")
    log("")
    log("==========================================")

    log("")
    log("CONGRATULATIONS.")
    log("")
    log("YOU SUCCESSFULLY DOWNLOADED ABSOLUTELY NOTHING.")
    log("")

    log("BONUSES:")
    log("")
    log("+9,000 imaginary FPS")
    log("+14 chair horsepower")
    log("+1 administrative pigeon")
    log("+2 liters RAM fluid")
    log("+0 actual RAM")
    log("+37 questionable decisions")
    log("")

    log("FINAL SYSTEM STATUS:")
    log("")
    log("               COOKED")
    log("")

    status.config(
        text="SUCCESS: NOTHING HAPPENED 💀",
        fg="red"
    )

    button.config(
        state="normal",
        text="🔥 DOWNLOAD EVEN MORE RAM 🔥"
    )

    running = False


# ==========================================================
# CONNECT BUTTON
# ==========================================================

button.config(
    command=start_download
)


# ==========================================================
# FOOTER
# ==========================================================

footer = tk.Label(
    root,
    text="ESC = escape this garbage   •   F11 = toggle fullscreen   •   Certified by trustmebro.gov",
    font=("Arial", 10),
    fg="gray",
    bg="black"
)

footer.pack(pady=(0, 8))


# ==========================================================
# GO
# ==========================================================

root.mainloop()