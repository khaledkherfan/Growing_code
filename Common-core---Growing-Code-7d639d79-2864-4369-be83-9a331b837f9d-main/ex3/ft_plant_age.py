def ft_plant_age() -> None:
    number = int(input("Enter plant age in days: "))
    if number >= 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
