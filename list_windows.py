import pygetwindow as gw

for title in gw.getAllTitles():
    if title.strip():
        print(title.encode("unicode_escape").decode("ascii"))
