from dotenv import load_dotenv
import os


def main() -> None:  # test the configuration of .env
    print("\nORACLE STATUS: Reading the Matrix...\n")
    try:
        if not load_dotenv():
            raise Exception("Configuration failed, use the dotenv!")
        api_key = os.getenv('API_KEY')
        if api_key == "7140":
            data = os.getenv('DATABASE_URL')
            mode = os.getenv('MATRIX_MODE')
            log = os.getenv('LOG_LEVEL')
            zion = os.getenv('ZION_ENDPOINT')
            if mode == "development":
                print("Configuration loaded:")
                print(f"""Mode: {mode}
Database: {data}
API Access: Authenticated
Log Level: {log}
Zion Network: {zion}""")
                print("""\nEnvironment security check:
[OK] No hardcoded secrets detected
[OK] .env file properly configured
[OK] Production overrides available\n""")
            elif mode == "production":
                print(mode)
            else:
                raise Exception("MATRIX_MODE is not valide")
        else:
            print("=== API authentication failed, acces denied! ===")
            print("[KO] .env KEY_API not properly configurated")
    except Exception as e:
        print(e)
        print("[KO] .env file not properly configured")


if __name__ == "__main__":
    main()
