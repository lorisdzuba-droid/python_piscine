def ft_count_harvest_recursive(n=None):
    if n is None:
        n = int(input("Days until harvest: "))

    def recursive_helper(current, total):
        if current <= total:
            print(f"Day {current}")
            recursive_helper(current + 1, total)
        else:
            print("Harvest time!")

    recursive_helper(1, n)
