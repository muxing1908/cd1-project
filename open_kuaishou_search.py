import time

import pyautogui

from project_config import KUAISHOU_SEARCH_URL
from script_helpers import save_screenshot

pyautogui.hotkey("ctrl", "t")
time.sleep(0.5)
pyautogui.write(KUAISHOU_SEARCH_URL, interval=0.01)
pyautogui.press("enter")
time.sleep(7)
save_screenshot("kuaishou_search_page.png")
