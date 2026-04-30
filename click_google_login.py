import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(1048, 532)
time.sleep(8)
save_screenshot("after_google_login_click.png")
