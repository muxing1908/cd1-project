import time

from script_helpers import find_haimeng_window, save_screenshot

target = find_haimeng_window()

if not target:
    raise SystemExit("Haimeng window not found")

target.activate()
time.sleep(2)
save_screenshot("haimeng_window_active.png")
