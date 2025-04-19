import tkinter as tk
from tkinter import ttk

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Youtuber Downloader")
        self.list_download = []
        self.treeProcessed = []
        self.input_url_value = tk.StringVar()
        self.set_screen()
        self.set_main_frame()
        self.set_input_frame()
        self.set_list_url_frame()
        self.set_processed_url_frame()

    def set_screen(self):
        width = 800
        height = 800
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        screenX = screen_width // 2 - width // 2
        screenY = screen_height // 2 - height //2
        self.root.geometry(f"{width}x{height}+{screenX}+{screenY}")
        self.root.resizable(False, False)

    def set_main_frame(self):
        self.mainFrame = tk.Frame(self.root, bd=2, relief="solid")
        self.mainFrame.pack(fill=tk.BOTH, expand=True)

    def set_input_frame(self):
        self.inputFrame = tk.Frame(self.mainFrame, width=200, height=100, padx=10, pady=10)
        self.inputFrame.pack(padx=20, pady=20, fill="both")

        labelUrl = tk.Label(self.inputFrame, text="Url:")
        labelUrl.grid(column=0, row=0, padx=(0,10))

        inputUrl = tk.Entry(self.inputFrame, background="white", textvariable=self.input_url_value)
        inputUrl.grid(column=1, row=0, sticky="ew")

        addUrlBtn = tk.Button(self.inputFrame, text="Add url", command=self.handle_add_url)
        addUrlBtn.grid(row=0, column=2, padx=(10,0))

        self.inputFrame.columnconfigure(1, weight=1)

    def handle_add_url(self):
        url = self.input_url_value.get()
        self.render_element_list_download(url)        
        print(url)

    def render_element_list_download(self, url):
        self.list_download.append(
            {
                "url": url,
                "title": "Titulo video",
                "video_code": "video_code",
                "size": "4.5mb",
                "mp3": "none",
                "captions": any,

            }
        )

        for element in self.list_download:
            check_element_to_download = tk.IntVar()
            checkbox = tk.Checkbutton()
            self.tree_view_download.insert(
                "", tk.END, values=(element["title"], element["url"], element["size"], element["mp3"], element["captions"])
            )


    def set_list_url_frame(self):
        self.labelUrlFrame = tk.LabelFrame(self.mainFrame, text="List urls", padx=10, pady=10, labelanchor="nw")
        self.labelUrlFrame.pack(padx=20, pady=20, expand=True)

        tableFrame = tk.Frame(self.labelUrlFrame)
        tableFrame.pack(fill="both")

        columns= ("Selection", "Title","Video Code", "Size", "mp3", "Captions")


        self.tree_view_download = ttk.Treeview(tableFrame, columns=columns, show="headings")

        # Setting columns name
        self.tree_view_download.heading("Selection", text="Selection")
        self.tree_view_download.heading("Title", text="Title")
        self.tree_view_download.heading("Video Code", text="Video Code")
        self.tree_view_download.heading("Size", text="Size")
        self.tree_view_download.heading("mp3", text="mp3")
        self.tree_view_download.heading("Captions", text="Captions")


        #Scrollbar
        scroll = ttk.Scrollbar(tableFrame, orient="vertical", command=self.tree_view_download.yview)
        self.tree_view_download.configure(yscrollcommand=scroll.set)

        scrollHorizontal = ttk.Scrollbar(tableFrame, orient="horizontal", command=self.tree_view_download.xview)
        self.tree_view_download.configure(xscrollcommand=scrollHorizontal.set)

        self.tree_view_download.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        scrollHorizontal.grid(row=1, column=0, sticky="ew")

        # Expansión dinámica de celdas
        tableFrame.rowconfigure(0, weight=1)
        tableFrame.columnconfigure(0, weight=1)

        self.set_buttons_url_frame()

    def set_buttons_url_frame(self):
        buttonsFrame = tk.Frame(self.labelUrlFrame)
        buttonsFrame.pack(fill="x")  # ocupa todo el ancho
        btnExplorer = tk.Button(buttonsFrame, text="Abrir Carpeta")
        btnExplorer.grid(row=1, column=0, padx=10, pady=10, sticky="nsew" )

        btnDownload = tk.Button(buttonsFrame, text="Descargar videos")
        btnDownload.grid(row=1, column=1, padx=10, pady=10, sticky="nsew" )

        btnCleanURL = tk.Button(buttonsFrame, text="Limpiar Url procesadas")
        btnCleanURL.grid(row=1, column=2, padx=10, pady=10, sticky="nsew" )

        buttonsFrame.columnconfigure((0,1,2), weight=1)


    def set_processed_url_frame(self):
        labelFrame = tk.LabelFrame(self.mainFrame, text="Processed urls", padx=10, pady=10, labelanchor="nw")
        labelFrame.pack(padx=20, pady=20, fill= "both", expand=True)
        tableFrame = tk.Frame(labelFrame)
        tableFrame.pack(fill="both")

        columns= ("Selection", "Title","Video Code", "Size", "mp3", "Captions")

        tree = ttk.Treeview(tableFrame, columns=columns, show="headings")

        # Setting columns name
        tree.heading("Selection", text="Selection")
        tree.heading("Title", text="Title")
        tree.heading("Video Code", text="Video Code")
        tree.heading("Size", text="Size")
        tree.heading("mp3", text="mp3")
        tree.heading("Captions", text="Captions")
        

        #Setting rows
        # tree.insert("", tk.END, values=("Juan", 30, "juan@mail.com","asdasdasdasd","asdasdasdasda"))
        # tree.insert("", tk.END, values=("Ana", 25, "ana@mail.com","asdasdasdasd","asdasdasdasda"))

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


        
