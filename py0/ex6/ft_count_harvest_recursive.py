def print_rec_days(days) -> None:
    if days <= 0:
        return
    print_rec_days(days - 1)
    print(f"Day {days}")


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    print_rec_days(days)
    print("Harvest time!")


if __name__ == "__main__":
    ft_count_harvest_recursive()
