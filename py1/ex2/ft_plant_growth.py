class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth: float) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def age(self) -> None:
        self.height += self.growth

    def grow(self) -> None:
        for day in range(1, 8):
            print(f"=== Day {day} ===")
            self.age()
            self.show()


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 25, 30, 0.8)
    rose.show()
    rose.grow()


if __name__ == "__main__":
    main()
