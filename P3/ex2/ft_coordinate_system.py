# noqa
# flake8: noqa: ANN101
# !/usr/bin/env python3
import sys
import math


class Coordinate():
    """Store 3D coordinates."""

    def __init__(self, x: int, y: int, z: int) -> None:
        """Initiaise.

        Args:
            x (int): x position
            y (int): y position
            z (int): z position
        """
        self.coord = (x, y, z)
        print(f"Position created: {self.coord}")

    def __getitem__(self, index: int) -> int:
        """Retrieve coordinate component by index.

        Allows Coordinate objects to be indexed like tuples/lists.

        Args:
            index (int): Index of coordinate (0=x, 1=y, 2=z).

        Returns:
            int: The coordinate value at the specified index.

        Raises:
            IndexError: If index is out of range (not 0, 1, or 2).
        """
        return self.coord[index]

    @staticmethod
    def dist(c1: tuple, c2: tuple) -> None:
        """Calculate the distance between 2 points.

        Args:
            c1 (Coordinate): Tuple(x,y,z)
            c2 (Coordinate): Tuple(x,y,z)
        """
        dist = math.sqrt((c2[0] - c1[0])**2 +
                         (c2[1] - c1[1])**2 +
                         (c2[2] - c1[2])**2)
        print(f"Distance between {c1.coord} and {c2.coord}: {dist:.2f}\n")  # type: ignore


print("=== Game Coordinate System ===\n")
coord1 = Coordinate(10, 20, 5)
coord2 = Coordinate(0, 0, 0)
Coordinate.dist(coord2, coord1)  # type: ignore
i = len(sys.argv)
if i == 2:
    try:
        x, y, z = map(int, sys.argv[1].split(','))
        print(f'Parsing coordinate: "{sys.argv[1]}"')
        tupl = Coordinate(x, y, z)
        Coordinate.dist(coord2, tupl)  # type: ignore
        print("Unpacking demonstration:")
        x, y, z = tupl.coord
        print(f"Player at x={x}, y={y}, z={z}")
    except Exception as a:
        print(f"Parsing invalid coordinate: {sys.argv[1]}")
        print(f"Parsing error: {a}")
        print(f"Error details - Type: {type(a).__name__}, Args: ({a})\n")
if i == 4:
    print(f"Parsing Error: {sys.argv[1:]} are not writen '<a,b,c>'")
elif i > 2:
    print("Parsing Error: you need one string of 3 \
int int the format '<a,b,c>'")
