import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(372, 334)
time.sleep(1.5)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(8)

save_screenshot("after_clipboard_upload.png")
