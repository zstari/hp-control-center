#!/usr/bin/env python3
import re, subprocess, time

MIN_INTERVAL = 4.0      # legalább 4 mp teljen el két állítás között
LUX_REL_DEADBAND = 0.30 # legalább 30% fényváltozás kell az újraszámításhoz
LUX_ABS_DEADBAND = 25.0 # vagy minimum 25 lux eltérés

def get_max_brightness():
    res = subprocess.run([
        "busctl", "--user", "call",
        "org.kde.Solid.PowerManagement",
        "/org/kde/Solid/PowerManagement/Actions/BrightnessControl",
        "org.kde.Solid.PowerManagement.Actions.BrightnessControl",
        "brightnessMax"
    ], capture_output=True, text=True)
    if res.returncode == 0 and res.stdout.strip():
        try:
            return int(res.stdout.strip().split()[-1])
        except Exception:
            pass
    return None

def set_brightness_pct(pct, max_val):
    if max_val:
        target = max(1, int(round((pct / 100.0) * max_val)))
        res = subprocess.run([
            "busctl", "--user", "call",
            "org.kde.Solid.PowerManagement",
            "/org/kde/Solid/PowerManagement/Actions/BrightnessControl",
            "org.kde.Solid.PowerManagement.Actions.BrightnessControl",
            "setBrightness", "i", str(target)
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode == 0:
            return True
    res = subprocess.run(["brightnessctl", "set", f"{pct}%"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return res.returncode == 0

def lux_to_pct(lux):
    if lux <= 15: return 35
    if lux <= 60: return 50
    if lux <= 180: return 65
    if lux <= 400: return 75
    if lux <= 750: return 90
    return 100

last_pct = None
last_lux = None
last_change_time = 0.0
max_val = get_max_brightness()

proc = subprocess.Popen(
    ["monitor-sensor"],
    stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL,
    text=True,
    bufsize=1
)

for line in proc.stdout:
    m = re.search(r"Light changed:\s*([0-9]+(?:[.,][0-9]+)?)", line)
    if not m:
        continue
    lux = float(m.group(1).replace(",", "."))
    now = time.monotonic()

    if last_lux is not None:
        if (now - last_change_time) < MIN_INTERVAL:
            continue
        deadband = max(LUX_ABS_DEADBAND, last_lux * LUX_REL_DEADBAND)
        if abs(lux - last_lux) < deadband:
            continue

    target_pct = lux_to_pct(lux)
    if last_pct is None or target_pct != last_pct:
        if max_val is None:
            max_val = get_max_brightness()
        if set_brightness_pct(target_pct, max_val):
            last_pct = target_pct
            last_lux = lux
            last_change_time = now
