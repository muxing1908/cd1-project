import pyautogui
import time

# Minimize the foreground Codex window so Edge is unobstructed.
pyautogui.click(884, 194)
time.sleep(1)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\edge_workspace_ready.png")
print("saved")
