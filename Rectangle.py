#kovic sourdif 404
#3 octobre
# Code qui retourne l'aire d'un carée

class Rectangle:
    def __init__(self, longeur, largeur):
        self.longeur = longeur
        self.largeur = largeur
        self.aire = int

    def calcul_aire(self):
        self.aire = (self.longeur * self.largeur)

    def afficher_info(self):
        print(f"La longeur du rectangle est de {self.longeur}. La largeur du rectangle est de {self.largeur}. Donc l'aire est de {self.aire}")


rect = Rectangle(10, 20)

rect.calcul_aire()
rect.afficher_info()