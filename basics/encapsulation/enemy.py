class enemy:
    type_of_enemy: str
    health_points: int = 100
    attack_power: int = 10

    def __init__(self, type_of_enemy, health_points, attack_power):
        self.__type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_power = attack_power

        print("An enemy of type " + self.__type_of_enemy + " has been created!")

    def talk(self):
        print(
            f"I am a {self.__type_of_enemy} with {self.health_points} health points and {self.attack_power} attack power!"
        )

    def walk_forward(self):
        print(f"The {self.__type_of_enemy} walks forward menacingly.")

    def attack(self):
        print(f"The {self.__type_of_enemy} attacks with {self.attack_power} power!")

    def get_type_of_enemy(self):
        return self.__type_of_enemy
