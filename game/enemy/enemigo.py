class Enemigo:
    """Clase base para enemigos."""
    def __init__(self, tipo, posicion_x=0, posicion_y=0, danio=1):
        self.tipo = tipo
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.danio = danio

    def mover(self, dx, dy=0):
        self.posicion_x += dx
        self.posicion_y += dy
        print(f"{self.tipo} se mueve a ({self.posicion_x}, {self.posicion_y}).")

    def atacar(self, objetivo):
        print(f"{self.tipo} ataca a {objetivo} causando {self.danio} de daño (simulado).")
