class Matriz:
    def __init__(self, nombre, filas, columnas, valores):
        self.nombre = nombre
        self.filas = filas
        self.columnas = columnas
        self.valores = valores

    # Para facilitar el guardado de datos
    def to_dict(self):
        return {
            "nombre": self.nombre,
            "filas": self.filas,
            "columnas": self.columnas,
            "valores": self.valores
        }

    @staticmethod
    def from_dict(data):
        return Matriz(
            nombre=data["nombre"],
            filas=data["filas"],
            columnas=data["columnas"],
            valores=data["valores"]
        )