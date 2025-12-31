import tkinter as tk
import math

class WinCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("360x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#1f1f1f")

        self.expression = ""
        self.text = tk.StringVar(value="0")

        self.create_display()
        self.create_buttons()

    # ---------------- DISPLAY ----------------
    def create_display(self):
        display = tk.Frame(self.root, bg="#1f1f1f")
        display.pack(fill="both", padx=10, pady=10)

        tk.Label(
            display, text="Standard",
            fg="white", bg="#1f1f1f",
            font=("Segoe UI", 14)
        ).pack(anchor="w")

        tk.Entry(
            display,
            textvariable=self.text,
            font=("Segoe UI", 36),
            justify="right",
            bd=0,
            bg="#1f1f1f",
            fg="white",
            insertbackground="white"
        ).pack(fill="both", pady=15)

    # ---------------- BASIC INPUT ----------------
    def press(self, value):
        if self.text.get() == "0":
            self.expression = str(value)
        else:
            self.expression += str(value)
        self.text.set(self.expression)

    def clear(self):
        self.expression = ""
        self.text.set("0")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.text.set(self.expression if self.expression else "0")

    # ---------------- ADVANCED OPERATIONS ----------------
    def square(self):
        try:
            value = float(self.text.get())
            self.update_result(value ** 2)
        except:
            self.text.set("Error")

    def cube(self):
        try:
            value = float(self.text.get())
            self.update_result(value ** 3)
        except:
            self.text.set("Error")

    def reciprocal(self):
        try:
            value = float(self.text.get())
            if value == 0:
                raise ZeroDivisionError
            self.update_result(1 / value)
        except:
            self.text.set("Error")

    def sqrt(self):
        try:
            value = float(self.text.get())
            if value < 0:
                raise ValueError
            self.update_result(math.sqrt(value))
        except:
            self.text.set("Error")

    def sign_toggle(self):
        try:
            value = float(self.text.get())
            self.update_result(-value)
        except:
            self.text.set("Error")

    def percent(self):
        try:
            value = float(self.text.get())
            self.update_result(value / 100)
        except:
            self.text.set("Error")

    def update_result(self, result):
        self.expression = str(result)
        self.text.set(self.expression)

    # ---------------- CALCULATE ----------------
    def calculate(self):
        try:
            expr = self.expression.replace("×", "*").replace("÷", "/").replace("−", "-")
            result = eval(expr)
            self.update_result(result)
        except:
            self.text.set("Error")
            self.expression = ""

    # ---------------- BUTTONS ----------------
    def create_buttons(self):
        frame = tk.Frame(self.root, bg="#1f1f1f")
        frame.pack(expand=True, fill="both")

        btn_cfg = {
            "font": ("Segoe UI", 14),
            "bd": 0,
            "fg": "white",
            "activebackground": "#4b4b4b"
        }

        buttons = [
            ["%", "CE", "x³", "⌫"],
            ["1/x", "x²", "²√x", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="]
        ]

        for r, row in enumerate(buttons):
            for c, text in enumerate(row):

                if text == "=":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#4fc3f7", fg="black",
                        font=("Segoe UI", 16),
                        command=self.calculate
                    )

                elif text == "%":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.percent,
                        **btn_cfg
                    )

                elif text == "x²":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.square,
                        **btn_cfg
                    )

                elif text == "x³":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.cube,
                        **btn_cfg
                    )

                elif text == "1/x":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.reciprocal,
                        **btn_cfg
                    )

                elif text == "²√x":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.sqrt,
                        **btn_cfg
                    )

                elif text == "±":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#3b3b3b",
                        command=self.sign_toggle,
                        **btn_cfg
                    )

                elif text in {"+", "−", "×", "÷"}:
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=lambda t=text: self.press(t),
                        **btn_cfg
                    )

                elif text == "CE":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.clear,
                        **btn_cfg
                    )

                elif text == "⌫":
                    btn = tk.Button(
                        frame, text=text,
                        bg="#2d2d2d",
                        command=self.backspace,
                        **btn_cfg
                    )

                else:
                    btn = tk.Button(
                        frame, text=text,
                        bg="#3b3b3b",
                        command=lambda t=text: self.press(t),
                        **btn_cfg
                    )

                btn.grid(row=r, column=c, padx=6, pady=6, sticky="nsew")

        for i in range(4):
            frame.columnconfigure(i, weight=1)
        for i in range(6):
            frame.rowconfigure(i, weight=1)


# ---------------- MAIN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    WinCalculator(root)
    root.mainloop()
