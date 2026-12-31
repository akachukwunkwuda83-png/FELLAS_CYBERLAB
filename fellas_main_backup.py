from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

Window.clearcolor = (0.02, 0.04, 0.09, 1)


class FellasDashboard(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=15
        )
            text="[b][color=00bfff]FELLAS CYBERLAB[/color][/b]",
            markup=True,
            font_size=30
        ))
            font_size=14
        ))

        layout.add_widget(Label(
            text="[b][color=00bfff]SYSTEM STATUS: READY[/color][/b]\n"
                 "FELLAS CORE | VERSION 1.3",
            markup=True,
            font_size=14,
            size_hint=(1, 0.15)
        ))layout.add_widget(Label(
    text="[b][color=00bfff]SYSTEM STATUS: READY[/color][/b]\n"
         "FELLAS CORE | VERSION 1.3",
    markup=True,
    font_size=14,
    size_hint=(1, 0.15)
))        ))

        layout.add_widget(Label(
            text="CYBERSECURITY LEARNING HUB",
            font_size=14
        ))

        tools = [
            "NETWORK TOOLS",
            "PASSWORD ANALYSER",
            "FILE INTEGRITY CHECKER",
            "SECURITY LOG ANALYSER"
        ]

        for name in tools:
            button = Button(
                text=name,
                bold=True,
                background_normal="",
                background_color=(0, 0.35, 0.75, 1)
            )
            layout.add_widget(button)

        about = Button(
            text="ABOUT FELLAS",
            background_normal="",
            background_color=(0, 0.6, 0.8, 1)
        )

        about.bind(
            on_press=lambda x:
            setattr(self.manager, "current", "about")
        )

        layout.add_widget(about)
        self.add_widget(layout)


class FellasAbout(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=15
        )

        layout.add_widget(Label(
            text="[b][color=00bfff]ABOUT FELLAS[/color][/b]",
            markup=True,
            font_size=30
        ))

        layout.add_widget(Label(
            text=(
                "WELCOME TO FELLAS CYBERLAB\n\n"
                "MISSION\n"
                "Learn. Build. Protect.\n\n"
                "CORE FEATURES\n"
                "Network Diagnostics\n"
                "File Integrity\n"
                "Security Log Analysis\n"
                "Python Development\n\n"
                "DEVELOPER: FELLAS\n"
                "VERSION: 1.2"
            ),
            halign="center"
        ))

        back = Button(
            text="BACK TO DASHBOARD",
            background_normal="",
            background_color=(0, 0.35, 0.75, 1)
        )

        back.bind(
            on_press=lambda x:
            setattr(self.manager, "current", "dashboard")
        )

        layout.add_widget(back)
        self.add_widget(layout)


class FellasCyberLab(App):
    def build(self):
        manager = ScreenManager()

        manager.add_widget(
            FellasDashboard(name="dashboard")
        )

        manager.add_widget(
            FellasAbout(name="about")
        )

        return manager


FellasCyberLab().run()
