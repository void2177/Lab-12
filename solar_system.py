from sun import Sun
from planet import Planet

class SolarSystem:
    def __init__(self):
        self.__the_sun: Sun = None
        self.__planets: list[Planet] = []

    def add_sun(self, the_sun: Sun):
        self.__the_sun = the_sun

    def add_planet(self, new_planet: Planet):
        if new_planet not in self.__planets:
            self.__planets.append(new_planet)

    def show_planets(self):
        for planet in self.__planets:
            print(planet)

    def move_planets(self):
        pass