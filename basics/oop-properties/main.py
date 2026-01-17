from enemy import *
from zombie import *
from ogre import *
from hero import *

def hero_battle(hero: Hero, e2: enemy):
    while hero.health_points > 0 and e2.health_points > 0:
        print("-----------------------")
        e2.talk()
        hero.attack()
        e2.special_attack()
        print(f"Hero has {hero.health_points} health points left.")
        print(f"{e2.get_type_of_enemy()} has {e2.health_points} health points left.")

        hero.attack()
        e2.health_points -= hero.attack_power
        e2.attack()
        hero.health_points -= e2.attack_power
        print("-----------------------")

    if hero.health_points <= 0:
        print(f"{e2.get_type_of_enemy()} wins!")
    else:
        print(f"Hero wins!")


# def battle(e1: enemy, e2: enemy):
#     e1.talk()
#     e2.talk()

#     while e1.health_points > 0 and e2.health_points > 0:
#         print("-----------------------")
#         e1.special_attack()
#         e2.special_attack()
#         print(f"{e1.get_type_of_enemy()} has {e1.health_points} health points left.")
#         print(f"{e2.get_type_of_enemy()} has {e2.health_points} health points left.")

#         e1.attack()
#         e2.health_points -= e1.attack_power
#         e2.attack()
#         e1.health_points -= e2.attack_power
#         print("-----------------------")

#     if e1.health_points <= 0:
#         print(f"{e2.get_type_of_enemy()} wins!")
#     else:
#         print(f"{e1.get_type_of_enemy()} wins!")


zombie = Zombie(100, 15)

# zombie.type_of_enemy = "zombie"

# zombie.attack_power = 15
# zombie.health_points = 50

bigOgre = Ogre(100, 30)

# zombie.attack()
# zombie.groan()
# print(zombie.get_type_of_enemy())
# zombie.infect()


# bigOgre.walk_forward()
# bigOgre.smash()
# bigOgre.roar()

# print("The " + bigOgre.get_type_of_enemy() + " has " + str(bigOgre.health_points) + " health points")
# print("The " + zombie.get_type_of_enemy() + " has " + str(zombie.health_points) + " health points")
hero = Hero(100, 50)

excalibur = Weapon("Excalibur", 20)
sword = Weapon('Sword', 15)
hammer = Weapon('Hammer', 25)
magicStaff = Weapon('Magic Staff', 100)

hero.weapon = magicStaff
hero.weapon_equip()

hero_battle(hero, bigOgre)
