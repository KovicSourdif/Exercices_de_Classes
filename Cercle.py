#kovic sourdif 404
#3 octobre
# Code qui retourne l'aire et la circonférence d'un cercle

from math import pi


class Cercle:
    def __init__(self):
        self.rayon = 3
        self.aire = float
        self.circ = float

    def calcul_aire(self):
        self.aire = (pi * (self.rayon ** 2))  # pi r^2
        return self.aire

    def calcul_circonference(self):
        self.circ = (2 * pi * self.rayon)
        return self.circ


cercle = Cercle()

print(f"L'aire du cercle est de {cercle.calcul_aire()} et sa cironférence est de {cercle.calcul_circonference()}")

