from enemy import *
import random


class Ogre(enemy):

    def __init__(self, health_points, attack_power):
        super().__init__(
            type_of_enemy="ogre", health_points=health_points, attack_power=attack_power
        )

    def smash(self):
        print("The ogre smashes everything around him!")

    def roar(self):
        print("ROOOAAARRR!!! ")

    def special_attack(self):
        did_special_attack = random.random() < 0.2
        if did_special_attack:
            self.attack_power += 20
            print("The ogre's attack power increased by 20 for a powerful smash!")
