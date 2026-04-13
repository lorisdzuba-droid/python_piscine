# noqa
# !/usr/bin/env python3


def read_file_safely(file_path: str) -> str | None:
    """Read a file in a secure way.

    Args:
        file_path (str): name of the file

    Returns:
        str: the content of the file
    """
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    file = None
    try:
        file = open(file_path, 'r')
        content = file.read()
        print("Input Stream active. The file is open\n")
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' doesn't existe")
        return None
    except Exception as e:
        print(f"Error inexpected: {type(e).__name__}: {e}")
        return None
    finally:
        if file:
            file.close()
    print(content)
    return (content)


content = read_file_safely("ancient_fragment.txt")
if content is not None:
    print("\nFile succefully printed")
