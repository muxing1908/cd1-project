import time

import pyautogui

from project_config import PREPARED_PRODUCT_IMAGE_PATH
from script_helpers import save_screenshot

product_path = str(PREPARED_PRODUCT_IMAGE_PATH)

pyautogui.click(291, 337)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(6)

save_screenshot("after_upload_fix.png")
