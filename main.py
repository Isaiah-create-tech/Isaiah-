
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.metrics import sp
import re

class CalculatorApp(App):

    def build(self):
        self.expression = ""
        self.history = []

        Window.clearcolor = (0, 0, 0, 1)

        main = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=8
        )

        title = Label(
            text="ISAIAH CALCULATOR",
            font_size=sp(20),
            color=(1, 0.8, 0.2, 1),
            size_hint_y=0.09
        )
        main.add_widget(title)

        self.display = Label(
            text="0",
            font_size=sp(42),
            halign="right",
            valign="middle",
            color=(1, 0.8, 0.2, 1),
            size_hint_y=0.23
        )

        self.display.bind(
            size=lambda obj, size:
            setattr(obj, "text_size", size)
        )

        main.add_widget(self.display)

        self.history_label = Label(
            text="RECENT HISTORY\nNo calculations yet",
            font_size=sp(14),
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=0.18,
            halign="left",
            valign="middle"
        )

        self.history_label.bind(
            size=lambda obj, size:
            setattr(obj, "text_size", size)
        )

        main.add_widget(self.history_label)

        grid = GridLayout(cols=4, spacing=8)

        buttons = [
            "C", "DEL", "%", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "-",
            "1", "2", "3", "+",
            "0", ".", "00", "="
        ]

        for item in buttons:

            is_operator = item in [
                "÷", "×", "-", "+", "="
            ]

            btn = Button(
                text=item,
                font_size=sp(26),
                background_normal="",
                background_color=(
                    (0.65, 0.4, 0.05, 1)
                    if is_operator
                    else (0.15, 0.15, 0.18, 1)
                )
            )

            btn.bind(
                on_press=lambda instance, value=item:
                self.press(value)
            )

            grid.add_widget(btn)

        main.add_widget(grid)

        return main

    def update_history(self):
        if self.history:
            self.history_label.text = (
                "RECENT HISTORY\n" +
                "\n".join(self.history[-4:][::-1])
            )
        else:
            self.history_label.text = (
                "RECENT HISTORY\nNo calculations yet"
            )

    def press(self, value):

        if value == "C":
            self.expression = ""

        elif value == "DEL":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                calculation = self.expression.replace("×", "*")
                calculation = calculation.replace("÷", "/")

                if not re.fullmatch(
                    r"[0-9+\-*/().% ]+",
                    calculation
                ):
                    raise ValueError()

                result = eval(
                    calculation,
                    {"__builtins__": {}},
                    {}
                )

                record = f"{self.expression} = {result}"

                self.history.append(record)
                self.history = self.history[-10:]

                self.expression = str(result)

                self.update_history()

            except Exception:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""

            self.expression += value

        self.display.text = self.expression or "0"


CalculatorApp().run()
