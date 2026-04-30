import time

from script_helpers import save_screenshot

for i in range(1, 5):
    save_screenshot(f"kuaishou_frame_{i}.png")
    time.sleep(1.5)

print("saved")
