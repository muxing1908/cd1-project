import pyautogui
import time

haimeng_url = "https://onnsa.cn/haimeng/workbench/foolproof"
product_path = r"C:\Users\Administrator\Pictures\宠物玩具带货\蝴蝶逗猫棒\产品原图\微信图片_20260416111730_42_6_9x16.jpg"

# Go back to Haimeng
pyautogui.hotkey("ctrl", "l")
time.sleep(0.4)
pyautogui.write(haimeng_url, interval=0.01)
pyautogui.press("enter")
time.sleep(5)

# Paste reference video into the field
pyautogui.click(336, 267)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "v")
time.sleep(1)

# Upload product image
pyautogui.click(368, 150)
time.sleep(2)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(8)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_filled.png")
print("saved")
