class Personaje:
    def __init__(self, nombre, posicion_x, posicion_y, vidas=3):
        self.nombre = nombre
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.vidas = vidas

    def mover(self, dx, dy):
        print(f"{self.nombre} se mueve a ({self.posicion_x + dx}, {self.posicion_y + dy})")

    def saltar(self):
        print(f"{self.nombre} salta.")

    def caer(self):
        print(f"{self.nombre} cae.")