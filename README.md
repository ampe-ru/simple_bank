# Simple Banking System

This repository contains a minimal interactive banking system implemented in Python (`bank.py`). It provides basic account management and transactions via a text menu.

## Features

- Create accounts with an initial balance
- Deposit and withdraw funds
- Check account balances
- List all accounts
- Transfer funds between accounts

## Requirements

- Python 3.6+

## Usage

1. Run the program:

   python3 bank.py

2. Use the interactive menu to select actions:

- `1` Create account
- `2` Deposit
- `3` Withdraw
- `4` Get balance
- `5` List accounts
- `6` Transfer funds
- `7` Exit

When prompted, enter the account number (string) and amounts as numbers (e.g., `100`, `50.25`).

## Examples

- Create an account `acc1` with initial balance `100`.
- Deposit `50` to `acc1`.
- Transfer `25` from `acc1` to `acc2` (ensure `acc2` exists).

## Notes and Known Limitations

- Account numbers are treated as strings.
- The program does minimal validation and prints messages to the console.
- Known issues in the current `bank.py` implementation:
  - The `transfer` method does not verify that the destination account exists before attempting to deposit.
  - `get_balance` prints an error and returns `None` when the account doesn't exist; the caller prints that `None` value.

## Next steps (optional)

- Add stronger input validation and error handling.
- Fix the `transfer` logic to check both accounts and handle failures atomically.
- Add unit tests for account operations.

