import sys
import subprocess

def main():
    print(" Checking Python environment...\n")

    # Show which Python is being used

    print(f" Python executable: {sys.executable}")
    print(f" Python version: {sys.version}\n")

    # Check important packages

    packages = ["pandas", "matplotlib", "Bio"]
    for pkg in packages:
        try:
            __import__(pkg if pkg != "Bio" else "Bio.SeqIO")
            print(f" {pkg} imported successfully")
        except ImportError:
            print(f" {pkg} NOT available")

    # Show first few installed packages
    
    print("\n Installed packages:")
    try:
        result = subprocess.run(
            ["pip", "list", "--disable-pip-version-check"],
            capture_output=True, text=True
        )
        lines = result.stdout.strip().splitlines()
        for line in lines[:10]:
            print("   " + line)
    except Exception as e:
        print("⚠️ Could not run pip list:", e)

    print("\n Environment check complete.")

if __name__ == "__main__":
    main()
