class Plant:
    name: str
    height: float
    age_var: int
    growth: float

    def __init__(self, name: str, height: float, age: int,
                 growth: float) -> None:
        self.name = name
        self.height = height
        self.age_var = age
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age_var} days old")

    def age(self) -> None:
        self.age_var += 1

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 1)


def main() -> None:
    rose = Plant("Rose", 25, 30, 1)
    oak = Plant("Oak", 200, 365, 1)
    cactus = Plant("Cactus", 5, 90, 1)
    sunflower = Plant("Suncflower", 80, 45, 1)
    fern = Plant("Fern", 15, 120, 1)
    print("Created: ")
    print("=== Plant Factory Output ===")


if __name__ == "__main__":
    main()
