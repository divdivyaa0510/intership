
import tkinter as tk


class Calculator:

    def __init__(self, root):

        self.root = root
        self.root.title("☁️ Sky Blue Calculator ☁️")
        self.root.geometry("360x540")

        self.root.configure(bg="#dff6ff")

        self.root.resizable(False, False)

        self.expression = ""

        self.display_var = tk.StringVar(value="0")
        self.history_var = tk.StringVar(value="")

        self.build_ui()

    def build_ui(self):

        display_frame = tk.Frame(
            self.root,
            bg="#dff6ff",
            pady=12
        )

        display_frame.pack(fill=tk.X, padx=12)

        tk.Label(
            display_frame,
            textvariable=self.history_var,
            font=("Comic Sans MS", 11),
            bg="#dff6ff",
            fg="#5aa9e6",
            anchor="e"
        ).pack(fill=tk.X)

        tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Comic Sans MS", 30, "bold"),
            bg="#dff6ff",
            fg="#1e3a5f",
            anchor="e",
            justify="right",
            wraplength=320,
            pady=10
        ).pack(fill=tk.X)

        tk.Frame(
            self.root,
            bg="#7ec8e3",
            height=3
        ).pack(fill=tk.X, padx=10, pady=5)

        buttons = [

            ["C", "±", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["⌫", "0", ".", "="]
        ]

        btn_frame = tk.Frame(
            self.root,
            bg="#dff6ff"
        )

        btn_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        for r, row in enumerate(buttons):

            for c, label in enumerate(row):

                btn = tk.Button(

                    btn_frame,

                    text=label,

                    font=("Comic Sans MS", 18, "bold"),

                    bg="#7ec8e3",

                    fg="white",

                    activebackground="#5aa9e6",

                    activeforeground="white",

                    relief=tk.FLAT,

                    bd=0,

                    cursor="hand2",

                    command=lambda l=label: self.on_press(l)
                )

                btn.grid(
                    row=r,
                    column=c,
                    padx=6,
                    pady=6,
                    sticky="nsew",
                    ipadx=8,
                    ipady=16
                )

                btn_frame.rowconfigure(r, weight=1)
                btn_frame.columnconfigure(c, weight=1)

    def on_press(self, key):

        if key == "C":

            self.expression = ""

            self.display_var.set("0")

            self.history_var.set("")

        elif key == "⌫":

            self.expression = self.expression[:-1]

            if self.expression:
                self.display_var.set(self.expression)

            else:
                self.display_var.set("0")

        elif key == "=":

            try:

                expr = (
                    self.expression
                    .replace("×", "*")
                    .replace("÷", "/")
                    .replace("−", "-")
                )

                result = eval(expr)

                if isinstance(result, float) and result.is_integer():
                    result = int(result)

                else:
                    result = round(result, 10)

                self.history_var.set(self.expression + " =")

                self.expression = str(result)

                self.display_var.set(self.expression)

            except ZeroDivisionError:

                self.display_var.set("Error: ÷0")

                self.expression = ""

            except:

                self.display_var.set("Error")

                self.expression = ""

        elif key == "±":

            try:

                val = float(self.expression)

                val = -val

                if val.is_integer():
                    val = int(val)

                self.expression = str(val)

                self.display_var.set(self.expression)

            except:
                pass

        elif key == "%":

            try:

                val = float(self.expression)

                val = val / 100

                self.expression = str(val)

                self.display_var.set(self.expression)

            except:
                pass

        else:

            if self.display_var.get() in ("Error", "Error: ÷0"):

                self.expression = ""

            self.expression += key

            self.display_var.set(self.expression)


if __name__ == "__main__":

    root = tk.Tk()

    app = Calculator(root)

    root.mainloop()
