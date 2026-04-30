from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parent
ASSETS_DIR = PROJECT_ROOT / "assets"
SCREENSHOTS_DIR = ASSETS_DIR / "screenshots"
IMAGES_DIR = ASSETS_DIR / "images"
REFERENCES_DIR = ASSETS_DIR / "references"

HAIMENG_URL = "https://onnsa.cn/haimeng/workbench/foolproof"
KUAISHOU_SEARCH_URL = "https://www.kuaishou.com/search/video?searchKey=%E8%9D%B4%E8%9D%B6%E9%80%97%E7%8C%AB%E6%A3%92"

# Update these values first after moving to a new computer.
SOURCE_PRODUCT_IMAGE_PATH = Path(
    r"C:\Users\Administrator\Pictures\瀹犵墿鐜╁叿甯﹁揣\铦磋澏閫楃尗妫抃浜у搧鍘熷浘\寰俊鍥剧墖_20260416111730_42_6.jpg"
)
PREPARED_PRODUCT_IMAGE_PATH = IMAGES_DIR / "product_9x16.jpg"
REFERENCE_URL_PATH = REFERENCES_DIR / "ref_url.txt"

EDGE_USER_DATA_DIR = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Edge" / "User Data"
EDGE_PROFILE_COPY_DIR = PROJECT_ROOT / "edge-profile-copy"
HAIMENG_WINDOW_KEYWORD = "娴锋ⅵ"
