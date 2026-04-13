# noqa
# !/usr/bin/env python3

def check_temperature(temp_str: str) -> str:
    """Validate temperature string and check if within 0-40°C range.

    Returns float temperature or raises ValueError if invalid.
    """
    print(f"Testing temperature: {temp_str}")
    try:
        int(temp_str)
    except Exception:
        print(f"Error: {temp_str} is not a valid number\n")
        return
    if 0 > int(temp_str):
        print(f"Error: {temp_str}"
              f"°C is too cold for plants (min 0°C)\n")
    elif 40 < int(temp_str):
        print(f"Error: {temp_str}"
              f"°C is too hot for plants (max 40°C)\n")
    else:
        print(f"Temperature {temp_str}°C is perfect for plants!\n")
        return (temp_str)


def test_temperature_input() -> None:
    """Run test case for temperature validation function."""
    test_case = ["25",  "abc", "100", "-50"]
    print("=== Garden Temperature Checker ===\n")
    for temp in test_case:
        (check_temperature(temp))

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
