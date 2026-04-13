# noqa
# !/usr/bin/env python3

def ft_crisis():
    """Open and close files."""
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    try:
        print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
        with open("lost_archive.txt", "r"):
            pass
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    finally:
        print("STATUS: Crisis handled, system stable\n")
    try:
        print("CRISIS ALERT: Attempting access to 'classified_vault.txt'...")
        with open("classified_data.txt", "r"):
            pass
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    finally:
        print("STATUS: Crisis handled, security maintained\n")
    try:
        print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")
        with open("standard_archive.txt") as file:
            line = file.read()
            print(f"SUCCESS: Archive recovered - ''{line}''")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        print("STATUS: Normal operations resumed\n")
    print("All crisis scenarios handled successfully. Archives secure.")


ft_crisis()
