import pyautogui
import time

product_path = r"C:\Users\Administrator\Pictures\宠物玩具带货\蝴蝶逗猫棒\产品原图\微信图片_20260416111730_42_6_9x16.jpg"
reference_url = "https://c.kuaishou.com/fw/photo/3xzxrg63kfyhvge?appType=21&cc=share_copylink&docId=9&et=1_i%2F2007592209772223681_h1836&fid=2672812573&followRefer=151&kpn=KUAISHOU&originShareId=18093891937613&photoId=3xzxrg63kfyhvge&shareId=18093891937613&shareMethod=TOKEN&shareMode=APP&shareObjectId=5196591163442968770&shareResourceType=PHOTO_OTHER&shareToken=X5hGsWVhiSUG1F7&shareType=1&shareUrlOpened=0&subBiz=PHOTO&timestamp=1728108059717&userId=3xxrjjcpgwyub6y"

# Upload product image
pyautogui.click(371, 335)
time.sleep(1.5)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(6)

# Fill reference video field
pyautogui.click(333, 455)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.write(reference_url, interval=0.01)
time.sleep(1)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_inputs_ready.png")
print("saved")
