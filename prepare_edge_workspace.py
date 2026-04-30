import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(884, 194)
time.sleep(1)
save_screenshot("edge_workspace_ready.png")
