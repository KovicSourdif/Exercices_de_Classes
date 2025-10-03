#kovic sourdif 404
#3 octobre
# Code qui crée une data class

from dataclasses import dataclass
import random


@dataclass
class PlayerStats:
    force: random.randint(1, 20)
    dexterite: random.randint(1, 20)
    constitution: random.randint(1, 20)
    intelligence: random.randint(1, 20)
    sagesse: random.randint(1, 20)
    charisme: random.randint(1, 20)
