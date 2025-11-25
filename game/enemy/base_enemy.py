class Enemigo:
    def __init__(self, tipo, posicion_x, posicion_y, danio=1):
        self.tipo = tipo
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.danio = danio

    def mover(self, dx, dy):
        print(f"{self.tipo} se mueve a ({self.posicion_x + dx}, {self.posicion_y + dy})")

    def atacar(self):
        print(f"{self.tipo} ataca y causa {self.danio} de daño.")