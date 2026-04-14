"""
main.py - Entry point for the Finance Tracker CLI.

Handles the main menu loop and user interaction flows.
All terminal I/O uses 'rich' for a polished experience.
Business logic is delegated to FinanceTracker (tracker.py).
Display logic is delegated to utils.py.
"""

import sys
from datetime import datetime

from rich.console import Console
from rich.prompt import Confirm, Prompt

from tracker import FinanceTracker
from utils import (
    display_category_breakdown,
    display_summary,
    display_transactions_table,
    print_error,
    print_header,
    print_success,
)

console = Console()
tracker = FinanceTracker()


# ------------------------------------------------------------------ #
# Flow functions — one per menu action
# ------------------------------------------------------------------ #

def add_transaction_flow(transaction_type: str) -> None:
    """
    Guide the user through adding a new transaction.
    Handles validation for amount and date before calling the tracker.
    """
    print_header(f"Add {transaction_type.capitalize()}")

    # Pick categories based on whether this is income or expense
    categories = (
        FinanceTracker.INCOME_CATEGORIES
        if transaction_type == "income"
        else FinanceTracker.EXPENSE_CATEGORIES
    )
    console.print(f"\n  [dim]Categories: {', '.join(categories)}[/dim]")
    category = Prompt.ask("  Category").lower().strip()
    if category not in categories:
        console.print(f"  [yellow]Unknown category, defaulting to 'other'[/yellow]")
        category = "other"

    # Validate amount
    amount_str = Prompt.ask("  Amount")
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print_error("Amount must be a positive number.")
        return

    description = Prompt.ask("  Description")

    # Optionally override the date
    use_today = Confirm.ask("  Use today's date?", default=True)
    date = None
    if not use_today:
        date = Prompt.ask("  Date (YYYY-MM-DD)")
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print_error("Invalid date format. Use YYYY-MM-DD.")
            return

    transaction = tracker.add_transaction(
        type_=transaction_type,
        amount=amount,
        category=category,
        description=description,
        date=date,
    )
    print_success(f"Transaction added! (ID: [bold]{transaction.id}[/bold])")


def delete_transaction_flow() -> None:
    """Ask for a transaction ID and delete it after confirmation."""
    print_header("Delete Transaction")
    transaction_id = Prompt.ask("  Transaction ID")

    if Confirm.ask(f"  Delete transaction [bold]{transaction_id}[/bold]?"):
        if tracker.delete_transaction(transaction_id):
            print_success("Transaction deleted.")
        else:
            print_error(f"No transaction found with ID '{transaction_id}'.")


def view_transactions_flow() -> None:
    """Display transactions, optionally filtered by type or category."""
    print_header("View Transactions")

    filter_choice = Prompt.ask(
        "  Filter by",
        choices=["none", "income", "expense", "category"],
        default="none",
    )

    type_filter = None
    category_filter = None

    if filter_choice in ("income", "expense"):
        type_filter = filter_choice
    elif filter_choice == "category":
        category_filter = Prompt.ask("  Category name")

    transactions = tracker.get_all(
        type_filter=type_filter,
        category_filter=category_filter,
    )

    if not transactions:
        console.print("  [yellow]No transactions found.[/yellow]")
    else:
        display_transactions_table(transactions)


# ------------------------------------------------------------------ #
# Main menu loop
# ------------------------------------------------------------------ #

def print_menu() -> None:
    """Print the main menu."""
    console.print("\n[bold cyan]╔══════════════════════════════╗[/bold cyan]")
    console.print("[bold cyan]║     💰  Finance Tracker      ║[/bold cyan]")
    console.print("[bold cyan]╚══════════════════════════════╝[/bold cyan]")
    console.print()
    console.print("  [bold]1.[/bold]  Add Income")
    console.print("  [bold]2.[/bold]  Add Expense")
    console.print("  [bold]3.[/bold]  View Transactions")
    console.print("  [bold]4.[/bold]  Summary & Balance")
    console.print("  [bold]5.[/bold]  Category Breakdown")
    console.print("  [bold]6.[/bold]  Delete Transaction")
    console.print("  [bold]7.[/bold]  Export to CSV")
    console.print("  [bold]8.[/bold]  Exit")
    console.print()


def main() -> None:
    """Main application loop — runs until the user chooses Exit."""
    while True:
        print_menu()
        choice = Prompt.ask("  Choose", choices=["1","2","3","4","5","6","7","8"])

        match choice:
            case "1":
                add_transaction_flow("income")
            case "2":
                add_transaction_flow("expense")
            case "3":
                view_transactions_flow()
            case "4":
                summary = tracker.get_summary()
                display_summary(summary)
            case "5":
                breakdown = tracker.get_by_category()
                display_category_breakdown(breakdown)
            case "6":
                delete_transaction_flow()
            case "7":
                filename = tracker.export_to_csv()
                print_success(f"Exported to [bold]{filename}[/bold]")
            case "8":
                console.print("\n  [cyan]Goodbye! 👋[/cyan]\n")
                sys.exit(0)


if __name__ == "__main__":
    main()
