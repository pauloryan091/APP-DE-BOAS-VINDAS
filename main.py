from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class WelcomeApp(App):
    def build(self):
        # LAYOUT
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # TITULO FIXO
        self.title_label = Label(
            text="App de Boas Vindas",
            font_size=25,
            bold=True,
            size_hint=(1, 0.3),
            halign="center",
            valign="middle"
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        layout.add_widget(self.title_label)

        # ENTRADA DE TEXTO
        self.text_input = TextInput(
            hint_text="Digite seu nome...",
            font_size=18,
            size_hint=(1, 0.2),
            multiline=False
        )
        layout.add_widget(self.text_input)

        # BOTAO
        self.button = Button(
            text="Enviar",
            font_size=18,
            size_hint=(1, 0.2),
            background_color=(0, 0.5, 1, 1),
            color=(1, 1, 1, 1)
        )
        self.button.bind(on_press=self.mostrar_mensagem)
        layout.add_widget(self.button)

        # MENSAGEM
        self.message_label = Label(
            text="",
            font_size=20,
            size_hint=(1, 0.5),
            halign="center",
            valign="middle"
        )
        self.message_label.bind(size=self.message_label.setter('text_size'))
        layout.add_widget(self.message_label)

        return layout

    def mostrar_mensagem(self, instance):
        nome = self.text_input.text.strip()
        if nome:
            self.message_label.text = f"Seja bem vindo, {nome}!"
        else:
            self.message_label.text = "Por favor, digite seu nome"
            self.text_input.text = ""
            self.text_input.focus = True


if __name__ == "__main__":
    WelcomeApp().run()
