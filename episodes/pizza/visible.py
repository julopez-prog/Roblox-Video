import ctypes as c
from pathlib import Path
import os
def title():
    return os.environ.get("DRAIN_TITLE",str(Path(__file__).resolve().parent/'work'/'OneSecondOfPizza.rbxlx')+' - Roblox Studio')
def visible():
    u=c.windll.user32
    h=u.FindWindowW(None,title())
    if h and u.IsIconic(h):u.ShowWindow(h,9)
    if h:u.SetForegroundWindow(h)
