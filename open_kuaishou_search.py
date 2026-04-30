import pyautogui
import time

pyautogui.hotkey("ctrl", "t")
time.sleep(0.5)
pyautogui.write("https://www.kuaishou.com/search/video?searchKey=%E8%9D%B4%E8%9D%B6%E9%80%97%E7%8C%AB%E6%A3%92", interval=0.01)
pyautogui.press("enter")
time.sleep(7)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\kuaishou_search_page.png")
print("saved")
