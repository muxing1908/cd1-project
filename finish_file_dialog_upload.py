import pyautogui
import time

product_path = r"C:\Users\Administrator\Pictures\宠物玩具带货\蝴蝶逗猫棒\产品原图\微信图片_20260416111730_42_6_9x16.jpg"

pyautogui.click(291, 337)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(6)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\after_upload_fix.png")
print("saved")
