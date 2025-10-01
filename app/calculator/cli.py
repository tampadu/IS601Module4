# app/calculator/cli.py
from app.calculation.calculation import CalculationFactory, Calculation
from app.operation.operations import get_operation_class


def get_number(prompt: str) -> float:
    """Prompt until user provides a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def show_help() -> None:
    """Display help instructions."""
    print("Calculator Help:")
    print("Available operations: add (+), subtract (-), multiply (*), divide (/)")
    print("Special commands:")
    print("  help    - show this help message")
    print("  history - show past calculations")
    print("  exit    - quit the calculator")


def calculator() -> None:
    """Main REPL loop for the calculator."""
    print("Welcome to the IS601 Command Line Calculator!")
    show_help()

    history: list[Calculation] = []

    while True:
        operation = input("\nEnter operation (or 'help', 'history', 'exit'): ").strip().lower()

        if operation in ["exit", "quit"]:
            print("Goodbye!")
            break

        if operation == "help":
            show_help()
            continue

        if operation == "history":
            if not history:
                print("No calculations yet.")
            else:
                for idx, calc in enumerate(history, 1):
                    if calc.error:
                        print(f"{idx}: {calc.operation_token} {calc.a} {calc.b} -> ERROR: {calc.error}")
                    else:
                        print(f"{idx}: {calc.operation_token} {calc.a} {calc.b} = {calc.result}")
            continue

        # Check if the operation exists
        if not get_operation_class(operation):
            print("Invalid operation. Type 'help' for options.")
            continue

        # Get numbers from user
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            # Create and perform calculation using the factory
            calc = CalculationFactory.create(operation, a, b)
            result = calc.perform()
            history.append(calc)
            print(f"Result: {result}")
        except Exception as e:
            calc.error = str(e)
            history.append(calc)
            print(f"Error: {e}")


def main():
    calculator()

if __name__ == "__main__":
    main()