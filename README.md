# 💰 Finance Tracker

A command-line personal finance tracker built with Python. Track income and expenses, view summaries, filter by category, and export your data to CSV — all from your terminal.

---

## Features

- **Add income & expenses** with categories, descriptions, and dates
- **View transactions** with optional filters (type or category)
- **Summary dashboard** showing total income, expenses, and current balance
- **Category breakdown** to see where money is coming from and going
- **Delete transactions** by ID
- **Export to CSV** for use in spreadsheets
- **Persistent storage** via a local JSON file — your data survives between sessions

---

## Project Structure

```
finance_tracker/
├── main.py          # Entry point: CLI menu and user interaction flows
├── tracker.py       # Core logic: FinanceTracker class (add, delete, query, save)
├── models.py        # Data model: Transaction dataclass
├── utils.py         # Display helpers: rich-based terminal formatting
├── requirements.txt # Dependencies
└── data/
    └── transactions.json   # Auto-created on first run
```

---

## Getting Started

**1. Clone or download the project**

```bash
git clone https://github.com/yourusername/finance-tracker.git
cd finance-tracker
```

**2. (Recommended) Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate     # macOS/Linux
venv\Scripts\activate        # Windows
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the app**

```bash
python main.py
```

---

## Usage

On launch you'll see the main menu:

```
╔══════════════════════════════╗
║     💰  Finance Tracker      ║
╚══════════════════════════════╝

  1.  Add Income
  2.  Add Expense
  3.  View Transactions
  4.  Summary & Balance
  5.  Category Breakdown
  6.  Delete Transaction
  7.  Export to CSV
  8.  Exit
```

### Adding a transaction

Choose **1** (income) or **2** (expense). You'll be prompted for:

| Field       | Example             |
|-------------|---------------------|
| Category    | `salary`, `food`    |
| Amount      | `1500.00`           |
| Description | `October paycheck`  |
| Date        | today or `YYYY-MM-DD` |

Each transaction gets an auto-generated 8-character ID (e.g. `a3f91b2c`).

### Viewing transactions

Choose **3** and filter by:
- **none** — show everything
- **income** or **expense** — filter by type
- **category** — filter by category name

### Exporting

Choose **7** to write all transactions to `export.csv` in the current directory.

---

## Tech Highlights

| Concept | Where used |
|---------|-----------|
| `@dataclass` with `__post_init__` validation | `models.py` |
| Class-based design with persistence | `tracker.py` |
| Separation of concerns (model / logic / display) | All files |
| Type hints throughout | All files |
| `rich` for terminal UI | `utils.py`, `main.py` |
| `json` for data persistence | `tracker.py` |
| `csv` module for export | `tracker.py` |
| `match`/`case` (Python 3.10+) | `main.py` |

---

## Requirements

- Python 3.10 or higher (uses `match`/`case` syntax)
- [rich](https://github.com/Textualize/rich) — for terminal formatting

---

## Data Storage

All transactions are stored in `data/transactions.json`. This file is created automatically on first run. To reset all data, delete this file.

Example entry:

```json
{
  "id": "a3f91b2c",
  "type": "expense",
  "amount": 12.50,
  "category": "food",
  "description": "Lunch",
  "date": "2024-11-01"
}
```

---

## Future Improvements

- Monthly budget limits with alerts
- Chart visualisation using `matplotlib`
- Search transactions by description keyword
- Multi-currency support
