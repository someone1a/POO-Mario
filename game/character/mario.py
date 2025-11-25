from .base_character import Personaje


class Mario(Personaje):
	"""Mario hereda de Personaje y añade una habilidad: lanzar_fuego."""
	def lanzar_fuego(self):
		print(f"{self.nombre} lanza una bola de fuego desde ({self.posicion_x}, {self.posicion_y}).")

