import tkinter as tk
from tkinter import messagebox, ttk

MORSE_CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.",
    "!": "-.-.--", "/": "-..-.", "(": "-.--.", ")": "-.--.-",
    "&": ".-...", ":": "---...", ";": "-.-.-.", "=": "-...-",
    "+": ".-.-.", "-": "-....-", "_": "..--.-", '"': ".-..-.",
    "$": "...-..-", "@": ".--.-.",
}


def text_to_morse(text):
    words = text.upper().split()
    encoded_words = []

    for word in words:
        letters = [MORSE_CODE.get(character, "") for character in word]
        encoded_words.append(" ".join(letter for letter in letters if letter))

    return " / ".join(encoded_words)


class MorseConverterApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Text to Morse Code")
        self.root.geometry("760x540")
        self.root.minsize(600, 440)

        self.setup_styles()
        self.setup_ui()

    def setup_styles(self) :
        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"))
        style.configure("Section.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("Primary.TButton", font=("Segoe UI", 11, "bold"))

    def setup_ui(self) -> None:
        main = ttk.Frame(self.root, padding=24)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Text to Morse Code", style="Title.TLabel").pack(
            anchor="w", pady=(0, 18)
        )

        ttk.Label(main, text="Enter text", style="Section.TLabel").pack(anchor="w")
        self.text_input = tk.Text(
            main,
            height=7,
            wrap="word",
            font=("Segoe UI", 12),
            padx=10,
            pady=10,
        )
        self.text_input.pack(fill="x", pady=(6, 14))

        button_row = ttk.Frame(main)
        button_row.pack(fill="x", pady=(0, 16))
        ttk.Button(
            button_row,
            text="Convert",
            command=self.convert,
            style="Primary.TButton",
        ).pack(side="left")
        ttk.Button(button_row, text="Clear", command=self.clear).pack(
            side="left", padx=8
        )
        ttk.Button(button_row, text="Copy Morse", command=self.copy_output).pack(
            side="right"
        )

        ttk.Label(main, text="Morse code", style="Section.TLabel").pack(anchor="w")
        self.output = tk.Text(
            main,
            height=7,
            wrap="word",
            font=("Consolas", 15),
            padx=10,
            pady=10,
            state="disabled",
        )
        self.output.pack(fill="both", expand=True, pady=(6, 0))

        self.root.bind("<Control-Return>", lambda event: self.convert())
        self.root.bind("<Escape>", lambda event: self.clear())

    def convert(self):
        source = self.text_input.get("1.0", "end-1c")
        morse = text_to_morse(source)

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", morse)
        self.output.configure(state="disabled")

    def clear(self):
        self.text_input.delete("1.0", "end")
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self.text_input.focus_set()

    def copy_output(self):
        morse = self.output.get("1.0", "end-1c")
        if not morse:
            messagebox.showinfo("Nothing to copy", "Convert some text first.")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(morse)
        messagebox.showinfo("Copied", "Morse code copied to the clipboard.")


def main():
    root = tk.Tk()
    MorseConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
