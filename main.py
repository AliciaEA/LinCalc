import tkinter as tk
from gui.sidebar import Sidebar
from gui.matrices_frame import MatricesFrame

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MatrixLab")
        self.geometry("800x600")

        # Sidebar
        self.sidebar = Sidebar(self)
        self.sidebar.pack(side="left", fill="y")

        # Panel derecho (contenido)
        self.container = tk.Frame(self)
        self.container.pack(side="right", expand=True, fill="both")

        # Frames de contenido
        self.frames = {}
        self.frames["Matrices"] = MatricesFrame(self.container)
        self.frames["Matrices"].pack(fill="both", expand=True)

        # Inicializar con Matrices
        self.show_frame("Matrices")

    def show_frame(self, name):
        frame = self.frames[name]
        frame.tkraise()

if __name__ == "__main__":
    app = App()
    app.mainloop()
