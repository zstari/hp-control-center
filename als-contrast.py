#!/usr/bin/env python3
import os, re, subprocess

OUTPUT = "eDP-1"
ICC_DIR = os.path.expanduser("~/.local/share/icc")
PROFILES = {
    1: os.path.join(ICC_DIR, "hp-sunlight-1.icc"),
    2: os.path.join(ICC_DIR, "hp-sunlight-2.icc"),
    3: os.path.join(ICC_DIR, "hp-sunlight-3.icc"),
}

current_level = None

def pick_level(lux, cur):
    if cur is None:
        if lux >= 1500: return 3
        if lux >= 900: return 2
        if lux >= 400: return 1
        return 0
    if cur == 0:
        if lux >= 1550: return 3
        if lux >= 950: return 2
        if lux >= 450: return 1
        return 0
    if cur == 1:
        if lux >= 1550: return 3
        if lux >= 950: return 2
        if lux <= 300: return 0
        return 1
    if cur == 2:
        if lux >= 1550: return 3
        if lux <= 300: return 0
        if lux <= 750: return 1
        return 2
    if cur == 3:
        if lux <= 300: return 0
        if lux <= 750: return 1
        if lux <= 1300: return 2
        return 3
    return 0

def apply_level(lvl):
    global current_level
    if lvl == current_level:
        return
    if lvl == 0:
        cmd = ["kscreen-doctor", f"output.{OUTPUT}.colorProfileSource.sRGB"]
    else:
        cmd = [
            "kscreen-doctor",
            f"output.{OUTPUT}.iccprofile.{PROFILES[lvl]}",
            f"output.{OUTPUT}.colorProfileSource.ICC",
        ]
    res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if res.returncode == 0:
        current_level = lvl

proc = subprocess.Popen(
    ["monitor-sensor"],
    stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL,
    text=True,
    bufsize=1,
)

for line in proc.stdout:
    m = re.search(r"Light changed:\s*([0-9]+(?:[.,][0-9]+)?)", line)
    if not m:
        continue
    lux = float(m.group(1).replace(",", "."))
    apply_level(pick_level(lux, current_level))
