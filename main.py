
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import webbrowser

Window.clearcolor = get_color_from_hex("#101827")


class WelcomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        title = Label(
            text="[b]⚡ ENERGY WORLD ⚡[/b]",
            markup=True,
            font_size=32,
            color=get_color_from_hex("#00E5FF"),
            size_hint=(1, 0.25)
        )

        subtitle = Label(
            text="محاسبه انرژی پتانسیل گرانشی",
            font_size=22,
            color=get_color_from_hex("#FFFFFF"),
            size_hint=(1, 0.15)
        )

        formula = Label(
            text="[b]E = m × g × h[/b]",
            markup=True,
            font_size=30,
            color=get_color_from_hex("#FFD700"),
            size_hint=(1, 0.2)
        )

        enter_button = Button(
            text="ENTER PROGRAM",
            font_size=20,
            background_color=get_color_from_hex("#0077FF"),
            size_hint=(1, 0.15)
        )

        enter_button.bind(
            on_press=lambda x: setattr(
                self.manager,
                "current",
                "calculator"
            )
        )

        support_button = Button(
            text="CONTACT SUPPORT",
            font_size=18,
            background_color=get_color_from_hex("#673AB7"),
            size_hint=(1, 0.12)
        )

        support_button.bind(
            on_press=lambda x: webbrowser.open(
                "https://rubika.ir/arad206jafari"
            )
        )

        exit_button = Button(
            text="EXIT",
            font_size=18,
            background_color=get_color_from_hex("#D32F2F"),
            size_hint=(1, 0.12)
        )

        exit_button.bind(
            on_press=lambda x: App.get_running_app().stop()
        )

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(formula)
        layout.add_widget(enter_button)
        layout.add_widget(support_button)
        layout.add_widget(exit_button)

        self.add_widget(layout)


class CalculatorScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=15
        )

        title = Label(
            text="[b]GRAVITATIONAL ENERGY[/b]",
            markup=True,
            font_size=24,
            color=get_color_from_hex("#00E5FF"),
            size_hint=(1, 0.18)
        )

        self.mass_input = TextInput(
            hint_text="Mass (kg)",
            multiline=False,
            input_filter="float",
            font_size=20,
            size_hint=(1, 0.13)
        )

        self.gravity_input = TextInput(
            hint_text="Gravity (m/s²)",
            multiline=False,
            input_filter="float",
            font_size=20,
            text="9.8",
            size_hint=(1, 0.13)
        )

        self.height_input = TextInput(
            hint_text="Height (m)",
            multiline=False,
            input_filter="float",
            font_size=20,
            size_hint=(1, 0.13)
        )

        calculate_button = Button(
            text="CALCULATE ENERGY",
            font_size=20,
            background_color=get_color_from_hex("#0077FF"),
            size_hint=(1, 0.15)
        )

        calculate_button.bind(
            on_press=self.calculate_energy
        )

        self.result_label = Label(
            text="Energy Result: -- J",
            font_size=22,
            color=get_color_from_hex("#FFD700"),
            size_hint=(1, 0.18)
        )

        back_button = Button(
            text="BACK",
            font_size=18,
            background_color=get_color_from_hex("#673AB7"),
            size_hint=(1, 0.12)
        )

        back_button.bind(
            on_press=lambda x: setattr(
                self.manager,
                "current",
                "welcome"
            )
        )

        layout.add_widget(title)
        layout.add_widget(self.mass_input)
        layout.add_widget(self.gravity_input)
        layout.add_widget(self.height_input)
        layout.add_widget(calculate_button)
        layout.add_widget(self.result_label)
        layout.add_widget(back_button)

        self.add_widget(layout)

    def calculate_energy(self, instance):

        try:
            mass = float(self.mass_input.text)
            gravity = float(self.gravity_input.text)
            height = float(self.height_input.text)

            if mass < 0 or gravity < 0 or height < 0:
                self.result_label.text = (
                    "Values must be positive!"
                )
                return

            energy = mass * gravity * height

            self.result_label.text = (
                f"Energy Result: {energy:.2f} J"
            )

        except ValueError:
            self.result_label.text = (
                "Please enter valid numbers!"
            )


class EnergyWorldApp(App):

    def build(self):

        manager = ScreenManager()

        manager.add_widget(
            WelcomeScreen(name="welcome")
        )

        manager.add_widget(
            CalculatorScreen(name="calculator")
        )

        return manager


if __name__ == "__main__":
    EnergyWorldApp().run()
