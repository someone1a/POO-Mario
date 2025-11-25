from .base_character import Personaje


class Luigi(Personaje):
	"""Luigi hereda de Personaje y añade usar_hongo."""
	def usar_hongo(self):
		print(f"{self.nombre} usa un hongo y obtiene poderes especiales.")

