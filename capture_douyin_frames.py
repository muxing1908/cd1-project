import time

from script_helpers import save_screenshot

for i in range(1, 6):
    save_screenshot(f"douyin_frame_{i}.png")
    time.sleep(1.4)

print("saved")
