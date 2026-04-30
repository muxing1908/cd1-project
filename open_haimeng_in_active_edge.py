import pyautogui
import time

pyautogui.hotkey("ctrl", "l")
time.sleep(0.5)
pyautogui.write("https://onnsa.cn/haimeng/workbench/foolproof", interval=0.02)
pyautogui.press("enter")
time.sleep(6)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_opened_in_edge.png")
print("saved")
