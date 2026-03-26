from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window


class MyApp(App):
    def build(self):
        self.last_operator = 0
        Window.size = (400, 600)
        self.title = "Calculator"
        layout = BoxLayout(orientation="vertical")
        self.text_input = TextInput(multiline=False, readonly=True,
                                    font_size=55, halign="right")
        layout.add_widget(self.text_input)
        self.list_operators = ["+", "*", "/"]
        self.all_operators = ["+", "-", "*", "/"]
        list_ = [['7', '8', '9', '/'],
                 ['4', '5', '6', '*'],
                 ['1', '2', '3', '-'],
                 ['.', '0', 'C', '+']]
        for i in list_:
            layout_1 = BoxLayout()
            for j in i:
                but_ = Button(text=j,
                             pos_hint={'center_x': 0.5,
                                    'center_y': 0.5})
                layout_1.add_widget(but_)
                but_.bind(on_press=self.on_button_press)
            layout.add_widget(layout_1)
        but_result = Button(text="=", pos_hint={'center_x': 0.5,
                                                'center_y': 0.5})
        but_result.bind(on_press=self.on_button_result)
        layout.add_widget(but_result)

        return layout

    def on_button_press(self, instance):
        text_input = self.text_input.text
        text = instance.text
        if text == 'C':
            self.text_input.text = ''
        else:
            # якщо перший символ оператор, а не цифра, окрім '-'
            if text_input == '' and text in self.list_operators:
                return
            # якщо другий '-' на початку виразу
            elif text_input == '-' and text == '-':
                return
            # виправив
            # якщо третій '-' в середині виразу
            elif (len(text_input) > 2 and text_input[-2] in self.all_operators
                  and text_input[-1] == '-' and text == '-'):
                return
            # видалити
            # elif (len(text_input) > 1 and text_input[-1] == '.'
            #       and text == '.'):
            #     return

            # якщо додані два оператори одразу один за одним, окрім '-'
            elif (text_input and text_input[-1] in self.all_operators
                  and text in self.list_operators):
                return
            # якщо першим символом є '.', то перед нею ставиться '0'
            elif (text_input == '' and text == '.'
                  or text_input and text_input[-1:] in self.all_operators
                  and text == '.'):
                text_input += '0'  # змінив
            # '1' змінив на '0' та дописав останню умову
            # якщо '.' ставиться другий раз
            elif (text_input and text_input[self.last_operator:].count('.') > 0
                  and text == '.'):
                return
            # зробив без 'else'
            elif text_input == '0' and text.isdigit():
                text_input = ''
            elif (len(text_input) > 2 and text_input[-2] in self.all_operators
                  and text_input[-1] == '0' and text.isdigit()):
                text_input = text_input[:-1]
            self.text_input.text = text_input + text
            if text in self.all_operators:
                self.last_operator = self.text_input.text.rfind(text)

    def on_button_result(self, instance):
        value = self.text_input.text
        calculate = True
        if value and value[-1] in self.all_operators:
            calculate = False
        if '/0' in value:
            calculate = False
        if len(value) > 3 and '/0' in value and value[value.find('/0')] == -2 and value[value.find('/0') + 2] != '.':
            calculate = False
        if calculate:
            res = eval(value)
            self.text_input.text = str(res)




my_app = MyApp()
my_app.run()