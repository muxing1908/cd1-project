import queue
import threading
import tkinter as tk

from pynput import mouse


class ClickHighlighter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Mouse Click Highlighter")
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.08)
        self.root.configure(bg="black")
        self.root.wm_attributes("-transparentcolor", "black")
        self.root.overrideredirect(True)

        self.canvas = tk.Canvas(
            self.root,
            bg="black",
            highlightthickness=0,
            bd=0,
        )
        self.canvas.pack(fill="both", expand=True)

        self.events = queue.Queue()
        self.root.after(16, self.process_events)

    def add_click(self, x, y):
        self.events.put((x, y))

    def process_events(self):
        while not self.events.empty():
            x, y = self.events.get_nowait()
            self.animate_ring(x, y)
        self.root.after(16, self.process_events)

    def animate_ring(self, x, y, step=0, max_steps=12):
        radius = 18 + step * 8
        color = "#FF2D55" if step < max_steps / 2 else "#FF6B81"
        width = max(3, 8 - step // 2)
        ring = self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            outline=color,
            width=width,
        )
        dot = self.canvas.create_oval(x - 8, y - 8, x + 8, y + 8, fill=color, outline="white", width=2)

        if step >= max_steps:
            self.canvas.delete(ring)
            self.canvas.delete(dot)
            return

        def next_frame():
            self.canvas.delete(ring)
            self.canvas.delete(dot)
            self.animate_ring(x, y, step + 1, max_steps)

        self.root.after(24, next_frame)

    def run(self):
        self.root.mainloop()


def start_listener(highlighter):
    def on_click(x, y, button, pressed):
        if pressed:
            highlighter.add_click(int(x), int(y))

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()


if __name__ == "__main__":
    app = ClickHighlighter()
    thread = threading.Thread(target=start_listener, args=(app,), daemon=True)
    thread.start()
    app.run()
