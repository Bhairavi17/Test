import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)
        self.display = tk.StringVar(value="0")
        self.first_number = None
        self.operation = None
        self.start_new_number = True

        tk.Entry(root, textvariable=self.display, justify="right", font=("Arial", 20),
                 width=16, state="readonly").grid(row=0, column=0, columnspan=4, padx=8, pady=8)

        buttons = [
            ("C", self.clear), ("÷", lambda: self.set_operation("/")),
            ("×", lambda: self.set_operation("*")), ("−", lambda: self.set_operation("-")),
            ("7", lambda: self.enter("7")), ("8", lambda: self.enter("8")),
            ("9", lambda: self.enter("9")), ("+", lambda: self.set_operation("+")),
            ("4", lambda: self.enter("4")), ("5", lambda: self.enter("5")),
            ("6", lambda: self.enter("6")), ("=", self.calculate),
            ("1", lambda: self.enter("1")), ("2", lambda: self.enter("2")),
            ("3", lambda: self.enter("3")), (".", lambda: self.enter(".")),
            ("0", lambda: self.enter("0")),
        ]
        for index, (label, command) in enumerate(buttons):
            tk.Button(root, text=label, command=command, font=("Arial", 16),
                      width=4, height=2).grid(row=index // 4 + 1, column=index % 4,
                                             padx=3, pady=3, sticky="nsew")

    def enter(self, character):
        current = self.display.get()
        if self.start_new_number or current == "Error":
            current = "0"
            self.start_new_number = False
        if character == ".":
            if "." not in current:
                current += "."
        elif current == "0":
            current = character
        else:
            current += character
        self.display.set(current)

    def clear(self):
        self.display.set("0")
        self.first_number = None
        self.operation = None
        self.start_new_number = True

    def set_operation(self, operation):
        if self.display.get() == "Error":
            return
        if self.operation is not None and not self.start_new_number:
            self.calculate()
            if self.display.get() == "Error":
                return
        self.first_number = float(self.display.get())
        self.operation = operation
        self.start_new_number = True

    def calculate(self):
        if self.operation is None or self.start_new_number:
            return
        second_number = float(self.display.get())
        try:
            if self.operation == "+":
                result = self.first_number + second_number
            elif self.operation == "-":
                result = self.first_number - second_number
            elif self.operation == "*":
                result = self.first_number * second_number
            else:
                result = self.first_number / second_number
            self.display.set(f"{result:g}")
        except ZeroDivisionError:
            self.display.set("Error")
        self.first_number = None
        self.operation = None
        self.start_new_number = True


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
