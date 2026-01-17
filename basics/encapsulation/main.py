from enemy import *

zombie = enemy("zombie", 50, 15)
# zombie.type_of_enemy = "zombie"

# zombie.attack_power = 15
# zombie.health_points = 50

bigZombie = enemy("big zombie", 200, 30)

zombie.attack()
print(zombie.get_type_of_enemy())
