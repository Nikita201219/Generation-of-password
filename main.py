from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView
from kivy.properties import NumericProperty, BooleanProperty
from random import randint

'''Когда вы переключаете экраны с помощью ScreenManager, kivy вызывает эти методы автоматически: on_pre_enter(), on_enter(), on_leave().'''

green = (.3, .7, 0, 1)
Window.clearcolor = green

one = ''
two = ''
three = ''
step = 1
count = 0

class ScrButton(Button):
    def __init__(self, screen, direction = 'right', goal = 'main', **kwargs):# screen - имя экрана на котором мы находимся сейчас. direction - направление куда экран поедет при нажатии на кнопку. goal - на какой экран мы попадем
        super().__init__(**kwargs)
        self.direction = direction
        self.screen = screen
        self.goal = goal

    def on_press(self):
        self.screen.manager.transition.direction = self.direction# когда будет нажата текущая кнопка то мы переключимся в ту сторону которую укажем
        self.screen.manager.current = self.goal# текущем экраном станет тот который указывали в ините

class MainScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)# подключаю возможности супер класса
        # создание лейаутов
        v = BoxLayout(orientation = 'vertical')
        h1 = BoxLayout()#size_hint = (.8, None), height = '25sp', spacing = '-300sp', padding = '-70sp')# по x лейаут займет 80% от экрана, а поля для ввода и текст которые будут установленны на этом лейауте будут занимать по половину лейаута. 30 пикселей это высота лейаута (вся высота 100 пикселей)
        h2 = BoxLayout()#size_hint = (1, 0.8))
        # текста
        ver = Label(text = '')
        hor1 = Label(text = '')
        hor2 = Label(text = '')
        text = Label(text = 'Генератор паролей')
        self.gen_password = Label(text = '', pos_hint = {'left':1})
        # кнопки
        self.generation = Button(text = 'Сгенерировать', size_hint = (.5, .6), pos_hint = {'right':.75})
        self.next = ScrButton(self, direction = 'down', goal = 'second', text = 'Недавние пароли', size_hint = (.5, .6), pos_hint = {'left':.75})
        # ввод цифр
        self.txt_inp = TextInput(multiline = False, input_filter = 'int', hint_text = 'количество символов', size_hint=(None, .2), width = '200sp')#)# чтобы менять параметры текста/строки для ввода, в начале нужно написать self.
        # функции кнопок
        self.generation.on_press = self.generate
        # установка лейаутов
        v.add_widget(ver)
        v.add_widget(text)
        v.add_widget(self.gen_password)
        v.add_widget(h1)
        h1.add_widget(hor1)
        h1.add_widget(self.txt_inp)
        h1.add_widget(hor2)
        v.add_widget(h2)
        h2.add_widget(self.generation)
        h2.add_widget(self.next)
        self.add_widget(v)

    def generate(self):
        global one, two, three, step, count
        sumbol1 = ''
        try:# попробовать
            count = int(self.txt_inp.text)# сделать значение txt_inp числом
        except:# если не получится
            count = 0
        if count <= 30:
            for i in range(count):
                self.passd = randint(1, 38)
                if self.passd == 1:
                    sumbol1 += '1'
                elif self.passd == 2:
                    sumbol1 += '2'
                elif self.passd == 3:
                    sumbol1 += '3'
                elif self.passd == 4:
                    sumbol1 += '4'
                elif self.passd == 5:
                    sumbol1 += '5'
                elif self.passd == 6:
                    sumbol1 += '6'
                elif self.passd == 7:
                    sumbol1 += '7'
                elif self.passd == 8:
                    sumbol1 += '8'
                elif self.passd == 9:
                    sumbol1 += '9'
                elif self.passd == 10:
                    sumbol1 += '0'
                elif self.passd == 11:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'q'
                    else:
                        sumbol1 += 'Q'
                elif self.passd == 12:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'w'
                    else:
                        sumbol1 += 'W'
                elif self.passd == 13:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'e'
                    else:
                        sumbol1 += 'E'
                elif self.passd == 14:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 't'
                    else:
                        sumbol1 += 'T'
                elif self.passd == 15:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'y'
                    else:
                        sumbol1 += 'Y'
                elif self.passd == 16:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'u'
                    else:
                        sumbol1 += 'U'
                elif self.passd == 17:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'i'
                    else:
                        sumbol1 += 'I'
                elif self.passd == 18:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'o'
                    else:
                        sumbol1 += 'O'
                elif self.passd == 19:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'p'
                    else:
                        sumbol1 += 'P'
                elif self.passd == 20:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'a'
                    else:
                        sumbol1 += 'A'
                elif self.passd == 21:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 's'
                    else:
                        sumbol1 += 'S'
                elif self.passd == 22:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'd'
                    else:
                        sumbol1 += 'D'
                elif self.passd == 23:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'f'
                    else:
                        sumbol1 += 'F'
                elif self.passd == 24:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'g'
                    else:
                        sumbol1 += 'G'
                elif self.passd == 25:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'h'
                    else:
                        sumbol1 += 'H'
                elif self.passd == 26:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'j'
                    else:
                        sumbol1 += 'J'
                elif self.passd == 27:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'k'
                    else:
                        sumbol1 += 'K'
                elif self.passd == 28:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'l'
                    else:
                        sumbol1 += 'L'
                elif self.passd == 29:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'z'
                    else:
                        sumbol1 += 'Z'
                elif self.passd == 30:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'x'
                    else:
                        sumbol1 += 'X'
                elif self.passd == 31:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'c'
                    else:
                        sumbol1 += 'C'
                elif self.passd == 32:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'v'
                    else:
                        sumbol1 += 'V'
                elif self.passd == 33:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'b'
                    else:
                        sumbol1 += 'B'
                elif self.passd == 34:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'n'
                    else:
                        sumbol1 += 'N'
                elif self.passd == 35:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'm'
                    else:
                        sumbol1 += 'M'
                elif self.passd == 36:
                    self.big = randint(1, 2)
                    if self.big == 2:
                        sumbol1 += 'r'
                    else:
                        sumbol1 += 'R'
                elif self.passd == 37:
                    sumbol1 += '_'
                elif self.passd == 38:
                    sumbol1 += '#'
            self.gen_password.text = sumbol1
        else:
            sumbol1 = 'Превышен лимит символов'
            self.gen_password.text = sumbol1
        if step == 1:
            one = sumbol1
            step += 1
        elif step == 2:
            two = sumbol1
            step += 1
        elif step == 3:
            three = sumbol1
            step = 1

class SecondScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)# подключаю возможности супер класса
        global one, two, three
        # текста
        save = Label(text = '3 недавних пароля')
        self.first = Label(text = '.')
        self.second = Label(text = '.')
        self.third = Label(text = '.')
        # лейауты
        v = BoxLayout(orientation = 'vertical')
        h1 = BoxLayout()
        h2 = BoxLayout()
        # кнопки
        behind = ScrButton(self, direction = 'up', goal = 'main', text = 'Назад', size_hint = (.5, .5), pos_hint = {'right':.75})
        # установка
        v.add_widget(save)
        h1.add_widget(self.first)
        h2.add_widget(self.second)
        h2.add_widget(self.third)
        v.add_widget(h1)
        v.add_widget(h2)
        v.add_widget(behind)
        self.add_widget(v)
    
    def on_enter(self):
        # Обновляем содержание при входе
        self.first.text = one
        self.second.text = two
        self.third.text = three

class MyApp(App):
    def build(self):
        sm = ScreenManager()# ScreenManager - это последовательность экранов
        sm.add_widget(MainScr(name = 'main'))# на последовательность экранов добавляем экземпляр класса "главный экран". когда мы запустим приложение этот экран появится первым
        sm.add_widget(SecondScr(name = 'second'))
        return sm

MyApp().run()





