import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(370, 505)
time.sleep(8)
save_screenshot("after_ai_analysis_click.png")
