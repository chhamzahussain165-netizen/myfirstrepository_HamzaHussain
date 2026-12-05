"""Entry point for the Multi-Level Academic & Career Guidance System.

Displays a simple text menu and delegates control to the appropriate
module. Each module exposes a `run()` function that encapsulates its
workflow.
"""

from matric_module import run as run_matric
from FSC_module import run as run_fsc
from university_module import run as run_university
from Jobian_module import run as run_jobian


def main():
    """Loop to display menu and process user choice."""
    while True:
        print("\n=== Academic & Career Guidance ===")
        print("1 - Matric Student")
        print("2 - FSC Student")
        print("3 - University Student")
        print("4 - Job Professional")
        print("0 - Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            run_matric()
        elif choice == "2":
            run_fsc()
        elif choice == "3":
            run_university()
        elif choice == "4":
            run_jobian()
        elif choice == "0":
            print("Exiting program. Good luck!")
            break
        else:
            print("Invalid selection, please try again.")


if __name__ == "__main__":
    main()
