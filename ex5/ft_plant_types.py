class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self._name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.growth_rate = growth_rate
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(
                f"{self._name.capitalize()}: "
                "Error, height can't be negative\n"
                "Height update rejected"
            )
        else:
            self._height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(
                f"{self._name.capitalize()}: "
                "Error, age can't be negative\n"
                "Age update rejected"
            )
        else:
            self._age = new_age

    def grow(self):
        self._height += self.growth_rate

    def age(self):
        self._age += 1

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height:.1f}cm, "
            f"{self._age} days old"
        )


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str, growth_rate: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float,
                 growth_rate: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter


class Vegetable(Plant):
    def __init__(self, name: str,
                 height: float, age: int,
                 harvest_season: str, nutritional_value: int,
                 growth_rate: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
