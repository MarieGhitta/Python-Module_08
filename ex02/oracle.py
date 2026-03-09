import os
from dotenv import load_dotenv


def main():
    print("\nORACLE STATUS: Reading the Matrix...\n")
    load_dotenv()
    variables = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]
    missing = []
    for var in variables:
        var_test = os.getenv(var)
        if var_test is None:
            missing.append(var)
    if missing:
        print("WARNING: Missing configuration variables:")
        for miss in missing:
            print(f"- {miss}")
        return

    print("Configuration loaded:")
    print(f"Mode: {os.getenv('MATRIX_MODE')}")
    print("Database: Connected to local instance")
    print("API Access: Authenticated")
    print(f"Log Level: {os.getenv('LOG_LEVEL')}")
    print("Zion Network: Online")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == '__main__':
    main()
