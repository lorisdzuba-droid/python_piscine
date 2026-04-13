# noqa
def ft_security(file_read: str, file_write: str) -> None:
    """Securly read a file and write its containt.

    Args:
        file_read (str): file to read
        file_write (str): file to write

    Returns:
        _type_: what was read
    """
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    try:
        data = None
        save = None
        print("Initiating secure vault access...")
        with open(file_read, "r") as source:
            print("Vault connection established with failsafe protocols\n")
            data = source.read()
            print("SECURE EXTRACTION:")
            lines = data.split('\n')[:-1]
            for line in lines:
                print(line)
            save = data.split('\n')[-1]
        with open(file_write, "w") as dest:
            dest.write(save)
            print(f"\nSECURE PRESERVATION:\n{save}")
    except FileNotFoundError as e:
        print(f"Error : {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    print("Vault automatically sealed upon completion\n")
    if data and save is not None:  # type: ignore
        print("All vault operations completed with maximum security.")
    return data  # type: ignore


ft_security("classified_data.txt", "security_protocols.txt")
