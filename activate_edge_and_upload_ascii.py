import time
import pyautogui
import pygetwindow as gw

product_path = r"D:\cd 1\product_9x16.jpg"

target = None
for title in gw.getAllTitles():
    if "海梦 - 跨境出海AI带货视频创作平台" in title:
        wins = gw.getWindowsWithTitle(title)
        if wins:
            target = wins[0]
            break

if target:
    target.activate()
    time.sleep(1)

# Ensure page is visible and click the product upload box.
pyautogui.click(370, 335)
time.sleep(1.2)

# Use ascii path for the file dialog.
pyautogui.write(product_path, interval=0.02)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\upload_ascii_result.png")
print("saved")
