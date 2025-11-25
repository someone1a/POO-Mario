class Personaje:
    """Clase base para personajes jugables."""
    def __init__(self, nombre, posicion_x=0, posicion_y=0, vidas=3):
        self.nombre = nombre
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.vidas = vidas

    def mover(self, dx, dy=0):
        self.posicion_x += dx
        self.posicion_y += dy
        print(f"{self.nombre} se mueve a ({self.posicion_x}, {self.posicion_y}).")

    def saltar(self):
        print(f"{self.nombre} salta desde ({self.posicion_x}, {self.posicion_y}).")

    def caer(self):
        print(f"{self.nombre} cae desde ({self.posicion_x}, {self.posicion_y}).")
