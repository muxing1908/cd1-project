import pyautogui
import time

# Click "使用 Google 账号登录"
pyautogui.click(1048, 532)
time.sleep(8)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\after_google_login_click.png")
print("saved")
