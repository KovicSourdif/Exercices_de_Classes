#kovic sourdif 404
#3 octobre
# Code qui combine la classe hero et la dataclasse


from dataclasses import dataclass
import random
import dice


@dataclass
class PlayerStats:
    force: int
    dexterite: int
    constitution: int
    intelligence: int
    sagesse: int
    charisme: int


statsjoueurs = PlayerStats(random.randint(1, 20), random.randint(1, 20),
                           random.randint(1, 20),
                           random.randint(1, 20), random.randint(1, 20), random.randint(1, 20))


class Hero:
    def __init__(self, nom):
        self.nb_vie = sum(dice.roll("2d10"))
        self.force_att = dice.roll("1d6")
        self.force_def = dice.roll("1d6")
        self.sagesse = statsjoueurs.sagesse
        self.nom = nom

    def faire_attaque(self):
        return dice.roll("1d6") + self.force_att

    def recevoir_dommages(self, qte_dommage):
        self.nb_vie -= qte_dommage - self.force_def

    def est_vivant(self):
        print(self.nb_vie > 0)


hero = Hero('Kovic')


