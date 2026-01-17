from weapon import *

class Hero:
    def __init__(self, health_points, attack_power):
        self.health_points = health_points
        self.attack_power = attack_power
        self.is_weapon_equipped = False
        self.weapon = None
    
    def weapon_equip(self):
        if self.weapon is not None and not self.is_weapon_equipped:
            self.attack_power += self.weapon.attack_increase
            self.is_weapon_equipped = True
    
    def attack(self):
        print(f"The hero attacks with {self.attack_power} power!")
    