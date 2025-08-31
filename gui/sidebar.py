import tkinter as tk

class Sidebar(tk.Frame):
    def __init__(self, master):
        super().__init__(master, width=150, bg="#2c3e50")
        self.master = master

        # Botones del sidebar
        buttons = ["Matrices", "Vectores", "Funciones", "Sistemas"]
        for b in buttons:
            btn = tk.Button(self, text=b, fg="white", bg="#34495e",
                            relief="flat", command=lambda name=b: master.show_frame(name))
            btn.pack(fill="x", pady=5, padx=5)