# HTML File Validator

A command-line Python program that reads an HTML file and validates its structure and tag nesting using a custom linked-list Stack.

## Files
- `main.py` — The command-line entry point. Reads a UTF-8 file and runs the validator.
- `tokenizer.py` — Scans the HTML string and breaks it into tokens (tags, text, comments, doctype).
- `validator.py` — Checks document structure and uses the Stack to ensure tags match in LIFO order.
- `stack.py` — A custom Stack implementation using a linked list (no built-in lists).

## How to Run

python main.py <path_to_html_file>