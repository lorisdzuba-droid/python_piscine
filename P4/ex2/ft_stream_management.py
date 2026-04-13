# noqa
import sys


def ft_stream_manage(id: str) -> None:
    """Take id and print it.

    Args:
        id (str): id
    """
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    print(f"Input Stream active. Enter archivist ID: {id}")
    print("Input Stream active. Enter status report: All systems nominal\n")
    sys.stdout.write(f"[STANDARD] Archive"
                     f" status from {id}: All systems nominal\n")
    print("[ALERT] System diagnostic: "
          "Communication channels verified", file=sys.stderr)
    sys.stdout.write("[STANDARD] Data transmission complete\n")
    sys.stdout.write("\nThree-channel communication test successful.\n")


id = input("Votre id: ")
ft_stream_manage(id)
