from .base_enemy import Enemigo


class KoopaTroopa(Enemigo):
	"""Koopa Troopa con casco que puede protegerse."""
	def usar_casco(self):
		print(f"{self.tipo} (Koopa Troopa) usa su casco para protegerse.")

