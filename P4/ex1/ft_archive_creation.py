# noqa
print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
try:
    print("Initializing new storage unit: new_discovery.txt")
    dest = open("new_discovery.txt", "w")
    print("Storage unit created successfully...\n")
    text = ["[FRAGMENT 001] New quantum algorithm discovered\n",
            "[FRAGMENT 002] Efficiency increased by 347%\n",
            "[FRAGMENT 003] Archived by Data Archivist trainee"]
    print("Inscribing preservation data...")
    for i in range(0, len(text)):
        print(text[i])
        dest.write(text[i])
except FileNotFoundError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {type(e).__name__} {e}")
finally:
    if dest is not None:  # type: ignore
        print("\nData inscription complete. Storage unit sealed.\n\
Archive 'new_discovery.txt' ready for long-term preservation")
        dest.close()  # type: ignore
