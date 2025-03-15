import tkinter as tk

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Youtuber Downloader")
        self.setScreen()
        # self.root.geometry("800x600+0+0")
        self.root.resizable(False, False)

        self.frame = tk.Frame(self.root)
        self.frame.pack(fill=tk.BOTH, expand=True)

        self.label = tk.Label(self.frame, text="Hello, World!")
        self.label.pack()

        self.button = tk.Button(self.frame, text="Click Me!", command=self.on_button_click)
        self.button.pack()

    def on_button_click(self):
        self.label.config(text="Button Clicked!")

    def setScreen(self):
        width = 800
        height = 600
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        screenX = screen_width // 2 - width // 2
        screenY = screen_height // 2 - height //2
        self.root.geometry(f"{width}x{height}+{screenX}+{screenY}")