import tkinter as tk
from tkinter import ttk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.expression = ""
        self.display_var = tk.StringVar()
        self._build_ui()

    def _build_ui(self):
        display = ttk.Entry(self, textvariable=self.display_var, justify="right", font=("Segoe UI", 20))
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
        ]

        for (text, row, col) in buttons:
            action = self._evaluate if text == "=" else self._append
            button = ttk.Button(self, text=text, command=lambda t=text, a=action: a(t))
            button.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

        clear = ttk.Button(self, text="C", command=self._clear)
        clear.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)

        back = ttk.Button(self, text="⌫", command=self._backspace)
        back.grid(row=5, column=2, columnspan=2, sticky="nsew", padx=3, pady=3)

        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.grid_columnconfigure(j, weight=1)

    def _append(self, char):
        self.expression += str(char)
        self.display_var.set(self.expression)

    def _clear(self):
        self.expression = ""
        self.display_var.set("")

    def _backspace(self):
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression)

    def _evaluate(self, _=None):
        try:
            result = str(eval(self.expression, {"__builtins__": None}, {}))
        except Exception:
            result = "Error"
        self.display_var.set(result)
        self.expression = "" if result == "Error" else result

if __name__ == "__main__":
    Calculator().mainloop()
