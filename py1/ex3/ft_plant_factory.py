class Plant:
    name: str
    height: float
    age_var: int
    growth: float

    def __init__(self, name: str, height: float, age: int,
                 growth: float = 1) -> None:
        self.name = name
        self.height = height
        self.age_var = age
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_var} days old")

    def age(self) -> None:
        self.age_var += 1

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 1)


def main() -> None:
    rose = Plant("Rose", 25, 30)
    oak = Plant("Oak", 200, 365)
    cactus = Plant("Cactus", 5, 90)
    sunflower = Plant("Sunflower", 80, 45)
    fern = Plant("Fern", 15, 120)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()


if __name__ == "__main__":
    main()
