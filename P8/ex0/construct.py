import sys
import os


def main():
    try:
        if os.environ.get('VIRTUAL_ENV'):  # check if we are in a virtual env
            v_path = os.environ.get('VIRTUAL_ENV')
            print("\nMATRIX STATUS: Welcome to the construct\n")
            print(f"Current Python: {sys.path[2]}")
            print(f"Virtual Environment: {str(v_path).split('/')[-1]}")
            print(f"Environment Path: {v_path}")

            print("""\nSUCCESS: You're in an isolated environment!
Safe to install packages without affecting
the global system.\n""")
            print("Package installation path:")
            for path in sys.path:
                if path.split('/')[-1] == "site-packages":
                    path = path.split('/')[-3:]
                    path2 = '/'.join(path)
                    print(f"{v_path}/{path2}")

        else:  # if not print how to get in one
            print("\nMATRIX STATUS: You're still plugged in\n")
            print(f"Current Python: {sys.path[2]}")
            print("Virtual Environment: None detected")

            print("""\nWARNING: You're in the global environment!
The machines can see everything you install.

To enter the construct, run:
python3 -m venv matrix_env
source matrix_env/bin/activate # On Unix
matrix_env
Scripts
activate  # On Windows

Then run this program again.""")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
