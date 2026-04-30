from pathlib import Path

import pyautogui
import pygetwindow as gw

from project_config import HAIMENG_WINDOW_KEYWORD, REFERENCE_URL_PATH, SCREENSHOTS_DIR


def ensure_directories() -> None:
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


def save_screenshot(filename: str) -> Path:
    ensure_directories()
    path = SCREENSHOTS_DIR / filename
    pyautogui.screenshot().save(path)
    print(path)
    return path


def read_reference_url() -> str:
    return REFERENCE_URL_PATH.read_text(encoding="utf-8").strip()


def find_haimeng_window():
    for title in gw.getAllTitles():
        if HAIMENG_WINDOW_KEYWORD in title:
            windows = gw.getWindowsWithTitle(title)
            if windows:
                return windows[0]
    return None
