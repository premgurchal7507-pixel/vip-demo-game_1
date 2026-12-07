from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget

class VipDemoApp(App):
    money = 999999999999
    vip = True

    def build(self):
        self.title = "VIP Demo Game"
        root = BoxLayout(
            orientation="vertical",
            padding=dp(24),
            spacing=dp(14),
        )

        root.add_widget(Widget(size_hint_y=0.25))
        heading = Label(
            text="[b]VIP DEMO GAME[/b]",
            markup=True,
            font_size="28sp",
            size_hint_y=None,
            height=dp(56),
        )
        root.add_widget(heading)

        self.status_label = Label(
            text=self.status_text(),
            font_size="18sp",
            halign="center",
            valign="middle",
        )
        self.status_label.bind(size=lambda obj, size: setattr(obj, "text_size", size))
        root.add_widget(self.status_label)

        check_button = Button(
            text="1. Check Money",
            size_hint_y=None,
            height=dp(54),
            font_size="18sp",
        )
        check_button.bind(on_press=self.check_money)
        root.add_widget(check_button)

        add_button = Button(
            text="2. Add Unlimited Money",
            size_hint_y=None,
            height=dp(54),
            font_size="18sp",
        )
        add_button.bind(on_press=self.add_money)
        root.add_widget(add_button)

        exit_button = Button(
            text="3. Exit",
            size_hint_y=None,
            height=dp(54),
            font_size="18sp",
        )
        exit_button.bind(on_press=lambda *_: self.stop())
        root.add_widget(exit_button)
        root.add_widget(Widget(size_hint_y=0.25))
        return root

    def status_text(self):
        status = "PREMIUM" if self.vip else "FREE"
        return f"Player: VIP\\nStatus: {status}\\nMoney: {self.money:,}"

    def check_money(self, *_):
        self.status_label.text = f"Your Money: {self.money:,}"

    def add_money(self, *_):
        self.money = 999999999999999
        self.status_label.text = "UNLIMITED MONEY ACTIVATED!\\n" + self.status_text()

if __name__ == "__main__":
    VipDemoApp().run()
