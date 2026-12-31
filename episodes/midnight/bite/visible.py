"""Restore only the approved edit window if it is minimized. Never change the active game."""

import ctypes as c


def visible():
    u = c.windll.user32
    h = u.FindWindowW(None, "Untitled Experience - Roblox Studio")
    if h and u.IsIconic(h):
        u.ShowWindow(h, 9)
    if h: u.SetForegroundWindow(h)
