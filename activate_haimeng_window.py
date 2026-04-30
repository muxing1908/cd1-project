import pygetwindow as gw
import pyautogui
import time

target = None
for title in gw.getAllTitles():
    if "海梦 - 跨境出海AI带货视频创作平台" in title:
        target = gw.getWindowsWithTitle(title)[0]
        break

if not target:
    raise SystemExit("Haimeng window not found")

target.activate()
time.sleep(2)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_window_active.png")
print("saved")
