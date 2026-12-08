class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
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

    def show(self) -> None:
        print(
            f"{self._name.capitalize()}: {self._height:.1f}cm, "
            f"{self._age} days old"
        )


def main() -> None:
    print("=== Garden Security System ===")
    plant = Plant("rose", 15, 10)
    print("Plant created: ", end="")
    plant.show()
    plant.set_height(25)
    print(f"\nHeight updated: {plant.get_height()}cm")
    plant.set_age(30)
    print(f"Age updated: {plant.get_age()} days\n")

    plant.set_height(-5)
    plant.set_age(-2)

    print("\nCurrent state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
