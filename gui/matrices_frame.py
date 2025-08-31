import tkinter as tk
from tkinter import messagebox
from models.matriz import Matriz
from utils.json_utils import leer_json, escribir_json

class MatricesFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.entradas = []
        self.matriz_actual = None
        
        #Seccion de Creacion
        tk.Label(self, text="Nombre de la matriz: ").pack()
        self.nombre_entry = tk.Entry(self)
        self.nombre_entry.pack()

        tk.Label(self, text="Filas: ").pack()
        self.filas_entry = tk.Entry(self)
        self.filas_entry.pack()

        tk.Label(self, text="Columnas: ").pack()
        self.columnas_entry = tk.Entry(self)
        self.columnas_entry.pack()

        tk.Button(self, text="Generar Tabla: ", command=self.generar_tabla).pack(pady=5)
        tk.Button(self, text="Guardar Matriz", command=self.guardar_matriz).pack(pady=5)
        
        #El frame donde se generara la tabla

        self.frame_tabla = tk.Frame(self)
        self.frame_tabla.pack(pady=10)

       # Listado de Matrices guardadas
        self.frame_listado = tk.Frame(self)
        self.frame_listado.pack(pady=10)
        self.mostrar_listado()

    def generar_tabla(self):
        for widget in self.frame_tabla.winfo_children():
            widget.destroy()
        
        filas = int(self.filas_entry.get())
        columnas = int(self.columnas_entry.get())
        self.entradas = []
        
        for i in range(filas):
            fila_entradas = []
            for j in range(columnas):
                entry = tk.Entry(self.frame_tabla, width=6)
                entry.grid(row=i, column=j, padx=1, pady=1)
                fila_entradas.append(entry)
            self.entradas.append(fila_entradas)

    def leer_tabla(self):
        matriz = []
        for fila in self.entradas:
            fila_valores = [int(e.get()) for e in fila]
            matriz.append(fila_valores)
        return matriz
    
    def guardar_matriz(self):
        nombre = self.nombre_entry.get()
        if not nombre:
            messagebox.showerror("Error", "El nombre de la matriz no puede estar vacío.")
            return
        valores = self.leer_tabla()

        nueva_matriz = Matriz(nombre, len(valores), len(valores[0]), valores)
        try:
            datos = leer_json("data/matrices.json")
        except FileNotFoundError:
            datos = []
        datos.append(nueva_matriz.to_dict())
        escribir_json("data/matrices.json", datos)
        messagebox.showinfo("Éxito", f"Matriz '{nombre}' guardada correctamente.")
        self.mostrar_listado()

    def mostrar_listado(self):
        for widget in self.frame_listado.winfo_children():
            widget.destroy()
        try:
            datos = leer_json("data/matrices.json")
            for matriz in datos:
                tk.Label(self.frame_listado, text=matriz["nombre"]).pack()
        except FileNotFoundError:
            pass
        
