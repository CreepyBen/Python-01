class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.days = age

    def show(self):
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, {self.days} days old"
        )


def main():
    plants = [
        Plant("rose", 25, 30),
        Plant("oak", 200, 365),
        Plant("cactus", 5, 90),
        Plant("sunflower", 80, 45),
        Plant("fern", 15, 120),
	]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
    
       

if __name__ == "__main__":
    main()