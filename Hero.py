#kovic sourdif 404
#3 octobre
# Code qui crée une classe héro

import dice


class Hero:
    def __init__(self, nom):
        self.nb_vie = sum(dice.roll("2d10"))
        self.force_att = sum(dice.roll("1d6"))
        self.force_def = sum(dice.roll("1d6"))
        self.nom = nom

    def faire_attaque(self):
        return dice.roll("1d6") + self.force_att

    def recevoir_dommages(self, qte_dommage):
        self.nb_vie -= qte_dommage - self.force_def

    def est_vivant(self):
        print(self.nb_vie > 0)
