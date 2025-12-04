from solar_system import SolarSystem

class Simulation:
    def __init__(selfself, solar_system: SolarSystem, width: int, height: int,
                 num_periods: int):
        self.__solar_system = solar_system
        self.__width = width
        self.__height = height
        self.__num_periods = num_periods

    def run(self):
        pass