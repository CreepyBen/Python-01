class Plant:
    def __init__(self, name, height, age, growth_rate):
        self.name = name
        self.height = height
        self.days = age
        self.initial_height = self.height
        self.growth_rate = growth_rate

    def get_growth(self):
        return (round(self.height - self.initial_height, 1))

    def show(self):
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, {self.days} days old"
        )

    def grow(self):
        self.height += self.growth_rate

    def age(self):
        self.days += 1

    def weekly_info(self):
        for i in range(1, 8):
            print(f"=== Day {i} ===")
            self.grow()
            self.age()
            self.show()
        print(f"Growth this week: {self.get_growth()}cm")


def main():
    plant = Plant("rose", 25, 30, 0.8)
    print("=== Garden Plant Growth ===")
    plant.show()
    plant.weekly_info()


if __name__ == "__main__":
    main()
