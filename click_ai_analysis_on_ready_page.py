import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(368, 610)
time.sleep(10)
save_screenshot("ai_analysis_after_ready.png")
