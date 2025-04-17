import tkinter as tk
from tkinter import ttk

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Youtuber Downloader")
        self.setScreen()

        self.setMainFrame()
        self.setInputFrame()
        self.listUrlFrame()
        self.setProcessedUrlFrame()

        self.label = tk.Label(self.mainFrame, text="Hello, World!")
        self.label.pack()

        self.button = tk.Button(self.mainFrame, text="Click Me!", command=self.on_button_click)
        self.button.pack()

    def on_button_click(self):
        self.label.config(text="Button Clicked!")

    def setScreen(self):
        width = 800
        height = 800
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        screenX = screen_width // 2 - width // 2
        screenY = screen_height // 2 - height //2
        self.root.geometry(f"{width}x{height}+{screenX}+{screenY}")
        self.root.resizable(False, False)

    def setMainFrame(self):
        self.mainFrame = tk.Frame(self.root, bd=2, relief="solid")
        self.mainFrame.pack(fill=tk.BOTH, expand=True)

    def setInputFrame(self):
        self.inputFrame = tk.Frame(self.mainFrame, width=200, height=100, padx=10, pady=10)
        self.inputFrame.pack(padx=20, pady=50, fill="both")

        labelUrl = tk.Label(self.inputFrame, text="Url:")
        labelUrl.grid(column=0, row=0, padx=(0,10))
        # labelUrl.pack(side=tk.LEFT, padx=(0,20), fill="both")

        inputUrl = tk.Entry(self.inputFrame, background="white")
        inputUrl.grid(column=1, row=0, sticky="ew")
        # inputUrl.pack(side=tk.LEFT, padx=(0, 20), fill="both")

        addUrlBtn = tk.Button(self.inputFrame, text="Add url")
        addUrlBtn.grid(row=0, column=2, padx=(10,0))

        self.inputFrame.columnconfigure(1, weight=1)
        # addUrlBtn.pack(side=tk.LEFT, fill="both")

    def listUrlFrame(self):
        self.labelUrlFrame = tk.LabelFrame(self.mainFrame, text="List urls", padx=10, pady=10, labelanchor="nw")
        self.labelUrlFrame.pack(padx=20, pady=20, expand=True)

        tableFrame = tk.Frame(self.labelUrlFrame)
        tableFrame.pack(fill="both")

        columns= ("Selection", "Option", "Size", "mp3", "url", "title")

        tree = ttk.Treeview(tableFrame, columns=columns, show="headings")

        # Setting columns name
        tree.heading("Selection", text="Selection")
        tree.heading("Option", text="Option")
        tree.heading("Size", text="Size")
        tree.heading("mp3", text="mp3")
        tree.heading("url", text="url")
        tree.heading("title", text="title")

        #Setting rows
        tree.insert("", tk.END, values=("Juan", 30, "juan@mail.com","asdasdasdasd","asdasdasdasda"))
        tree.insert("", tk.END, values=("Ana", 25, "ana@mail.com","asdasdasdasd","asdasdasdasda"))

        #Scrollbar
        scroll = ttk.Scrollbar(tableFrame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)

        scrollHorizontal = ttk.Scrollbar(tableFrame, orient="horizontal", command=tree.xview)
        tree.configure(xscrollcommand=scrollHorizontal.set)

        tree.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        scrollHorizontal.grid(row=1, column=0, sticky="ew")

        # Expansión dinámica de celdas
        tableFrame.rowconfigure(0, weight=1)
        tableFrame.columnconfigure(0, weight=1)

        self.setButtonsUrlFrame()

    def setButtonsUrlFrame(self):
        buttonsFrame = tk.Frame(self.labelUrlFrame)
        buttonsFrame.pack(fill="x")  # ocupa todo el ancho
        btnExplorer = tk.Button(buttonsFrame, text="Abrir Carpeta")
        btnExplorer.grid(row=1, column=0, padx=10, pady=10, sticky="nsew" )

        btnDownload = tk.Button(buttonsFrame, text="Descargar videos")
        btnDownload.grid(row=1, column=1, padx=10, pady=10, sticky="nsew" )

        btnCleanURL = tk.Button(buttonsFrame, text="Limpiar Url procesadas")
        btnCleanURL.grid(row=1, column=2, padx=10, pady=10, sticky="nsew" )

        buttonsFrame.columnconfigure((0,1,2), weight=1)


    def setProcessedUrlFrame(self):
        labelFrame = tk.LabelFrame(self.mainFrame, text="Processed urls", padx=10, pady=10, labelanchor="nw")
        labelFrame.pack(padx=20, pady=20, fill= "both", expand=True)
        tableFrame = tk.Frame(labelFrame)
        tableFrame.pack(fill="both")

        columns= ("Selection", "Option", "Size", "mp3", "url", "title")

        tree = ttk.Treeview(tableFrame, columns=columns, show="headings")

        # Setting columns name
        tree.heading("Selection", text="Selection")
        tree.heading("Option", text="Option")
        tree.heading("Size", text="Size")
        tree.heading("mp3", text="mp3")
        tree.heading("url", text="url")
        tree.heading("title", text="title")

        #Setting rows
        tree.insert("", tk.END, values=("Juan", 30, "juan@mail.com","asdasdasdasd","asdasdasdasda"))
        tree.insert("", tk.END, values=("Ana", 25, "ana@mail.com","asdasdasdasd","asdasdasdasda"))

        #Scrollbar
        scroll = ttk.Scrollbar(tableFrame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)

        scrollHorizontal = ttk.Scrollbar(tableFrame, orient="horizontal", command=tree.xview)
        tree.configure(xscrollcommand=scrollHorizontal.set)

        tree.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        scrollHorizontal.grid(row=1, column=0, sticky="ew")

        # Expansión dinámica de celdas
        tableFrame.rowconfigure(0, weight=1)
        tableFrame.columnconfigure(0, weight=1)


        
