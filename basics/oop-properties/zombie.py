from enemy import *
import random


class Zombie(enemy):

    def __init__(self, health_points, attack_power):
        super().__init__(
            type_of_enemy="zombie",
            health_points=health_points,
            attack_power=attack_power,
        )

    def groan(self):
        print("Grrrr... Braaains...")

    def infect(self):
        print("The zombie infects you with a deadly virus!")

    def special_attack(self):
        did_special_attack = random.random() < 0.3  # 30% chance
        if did_special_attack:
            self.health_points += 10
            self.attack_power += 5
            print("The zombie regenerated 10 health points and its attack power by 5!")
