class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(
            f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"
        )


def main():
    print("=== Garden Plant Registry ===")
    plant_1 = Plant("rose", 25, 30)
    plant_2 = Plant("sunflower", 80, 45)
    plant_3 = Plant("cactus", 15, 120)
    plant_1.show()
    plant_2.show()
    plant_3.show()


if __name__ == "__main__":
    main()
