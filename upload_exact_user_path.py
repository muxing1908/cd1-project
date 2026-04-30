import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(298, 337)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

save_screenshot("upload_exact_user_path_result.png")
