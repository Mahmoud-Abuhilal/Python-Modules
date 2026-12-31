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
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 25, 30, 0.8)
    rose.show()
    total: float = 0
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.age()
        rose.grow()
        rose.show()
        total += rose.growth
    print(f"Growth this week: {round(total, 1)}")


if __name__ == "__main__":
    main()
