from .base_enemy import Enemigo


class Goomba(Enemigo):
	"""Goomba, enemigo básico que puede saltar."""
	def saltar(self):
		print(f"{self.tipo} (Goomba) salta en ({self.posicion_x}, {self.posicion_y}).")

