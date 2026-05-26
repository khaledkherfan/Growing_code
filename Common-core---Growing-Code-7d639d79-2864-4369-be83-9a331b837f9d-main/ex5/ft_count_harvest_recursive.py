def ft_count_harvest_recursive() -> None:
    number = int(input("Days until harvest: "))
    i = 1

    def helper():
        nonlocal i
        if i > number:
            print("Harvest time!")
            return
        print("Day ", i)
        i += 1
        helper()

    helper()
