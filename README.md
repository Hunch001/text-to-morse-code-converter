# Text to Morse Code

A small desktop application that converts text to Morse code using Python's
built-in Tkinter GUI toolkit.

## Requirements

- Python 3.8 or newer
- Tkinter, which is included with most Python installations

No third-party Python packages are required. On some Linux distributions,
Tkinter must be installed separately (for example, with the `python3-tk`
system package).

## Run the application

From the project directory, run:

```bash
python main.py
```

Enter text and select **Convert**. Use **Copy Morse** to copy the result, or
**Clear** to reset the input and output. Keyboard shortcuts are **Ctrl+Enter**
to convert and **Escape** to clear.

Letters, digits, and the punctuation listed in `main.py` are converted.
Unsupported characters are omitted. Words are separated by `/` in the output.

## Run tests

The conversion tests use Python's standard-library `unittest` module:

```bash
python -m unittest discover -s tests -v
```

## License

No license has been selected yet. Until one is added, the repository does not
grant permission to reuse, modify, or distribute its contents.
