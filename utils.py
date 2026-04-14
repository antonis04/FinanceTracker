"""
utils.py - Display helpers for the Finance Tracker.
All terminal output lives here (using the 'rich' library for pretty formatting).
Keeping display logic separate from business logic makes both easier to maintain.
"""

from typing import List, Dict

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from models import Transaction

console = Console()


def print_header(title: str) -> None:
    """Print a bold section heading."""
    console.print(f"\n[bold underline]{title}[/bold underline]")


def print_success(message: str) -> None:
    """Print a green success message with a checkmark."""
    console.print(f"[bold green]✓  {message}[/bold green]")


def print_error(message: str) -> None:
    """Print a red error message with an X."""
    console.print(f"[bold red]✗  {message}[/bold red]")


def display_transactions_table(transactions: List[Transaction]) -> None:
    """
    Render a formatted table of transactions.
    Income rows are green, expense rows are red.
    Sorted newest-first (already handled by tracker.get_all).
    """
    table = Table(
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta",
        border_style="dim",
    )

    table.add_column("ID",          style="dim",    width=10)
    table.add_column("Date",                        width=12)
    table.add_column("Type",                        width=10)
    table.add_column("Category",                    width=14)
    table.add_column("Description",                 width=26)
    table.add_column("Amount",      justify="right", width=12)

    for t in transactions:
        color = "green" if t.type == "income" else "red"
        sign  = "+"     if t.type == "income" else "-"

        table.add_row(
            t.id,
            t.date,
            f"[{color}]{t.type.capitalize()}[/{color}]",
            t.category.capitalize(),
            t.description,
            f"[{color}]{sign}${t.amount:,.2f}[/{color}]",
        )

    console.print(table)
    console.print(f"[dim]  {len(transactions)} transaction(s) found[/dim]")


def display_summary(summary: Dict) -> None:
    """
    Render a summary panel showing income, expenses, and balance.
    Balance is green if positive, red if negative.
    """
    balance_color = "green" if summary["balance"] >= 0 else "red"

    content = (
        f"[green]  Income:    +${summary['total_income']:>10,.2f}[/green]\n"
        f"[red]  Expenses:  -${summary['total_expenses']:>10,.2f}[/red]\n"
        f"  {'─' * 26}\n"
        f"[{balance_color}]  Balance:    ${summary['balance']:>10,.2f}[/{balance_color}]\n\n"
        f"[dim]  {summary['transaction_count']} total transaction(s)[/dim]"
    )

    console.print(
        Panel(content, title="[bold]Financial Summary[/bold]", box=box.DOUBLE)
    )


def display_category_breakdown(breakdown: Dict) -> None:
    """
    Render a table showing income, expenses, and net for each category.
    Net is green for surplus categories, red for deficit.
    """
    if not breakdown:
        console.print("[yellow]  No transactions to break down.[/yellow]")
        return

    table = Table(
        box=box.SIMPLE_HEAD,
        header_style="bold blue",
        border_style="dim",
    )

    table.add_column("Category",  width=16)
    table.add_column("Income",    justify="right", width=14)
    table.add_column("Expenses",  justify="right", width=14)
    table.add_column("Net",       justify="right", width=14)

    for category, amounts in sorted(breakdown.items()):
        net = amounts["income"] - amounts["expense"]
        net_color = "green" if net >= 0 else "red"
        net_sign  = "+"     if net >= 0 else ""

        income_str   = f"[green]+${amounts['income']:,.2f}[/green]"   if amounts["income"]  else "[dim]—[/dim]"
        expense_str  = f"[red]-${amounts['expense']:,.2f}[/red]"      if amounts["expense"] else "[dim]—[/dim]"
        net_str      = f"[{net_color}]{net_sign}${net:,.2f}[/{net_color}]"

        table.add_row(category.capitalize(), income_str, expense_str, net_str)

    console.print(
        Panel(table, title="[bold]Category Breakdown[/bold]", box=box.ROUNDED)
    )
