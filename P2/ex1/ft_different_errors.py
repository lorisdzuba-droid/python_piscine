# noqa
# !/usr/bin/env python3

def garden_operations(i: int) -> None:
    """Fonction that test different type of error."""
    if i == 0:
        print("Testing ValueError...")
        int("abc")
    if i == 1:
        print("Testing ZeroDivisionError...")
        10/0
    if i == 2:
        print("Testing FileNotFoundError...")
        open("missing.txt")
    if i == 3:
        print("Testing KeyError...")
        plants = {"rose": "red"}
        plants["missing_plant"]
    if i == 4:
        print("Testing multiple errors together...")
        print("Caught all errors, but program continued!\n")


def test_error_types() -> None:
    """A fonction that call garden_operation \
    and catche the differents errors and print a message for each."""
    print("=== Garden Error Types Demo ===\n")
    for i in range(0, 5):
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, KeyError) as e:
            print(f"Caught error: {type(e).__name__}: {e}\n")
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
