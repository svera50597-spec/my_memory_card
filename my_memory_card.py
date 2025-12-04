#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QButtonGroup, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton, QGroupBox
from random import*

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

questions_list = []
questions_list.append(Question('Какой элемент является основным в конструкции воды?', 'Водород', 'Азот', 'Углерод', 'Кислород'))
questions_list.append(Question('Какой самый большой океан на Земле?', 'Тихий', 'Индийски', 'Атлантический', 'Северный Ледовитый'))
questions_list.append(Question('Какого цвета нету в радуге?', 'Розовый', 'Синий', 'Зелёный', 'Красный'))
questions_list.append(Question('Сколько городов в Московской области?', '74', '22', '49', '51'))
questions_list.append(Question('Какой из этих языков является официальным в Бразилии?', 'Португальский', 'Испанский', 'Итальянский', 'Французкий'))
questions_list.append(Question('В какой стране находится знаменитая гора Фудзи?', 'Япония', 'Китай', 'Южная Корея', 'Тайвань'))
questions_list.append(Question('Какое традиционное блюдо является национальным в Мексике?', 'Тако', 'Суши', 'Лазанья', 'Пироги'))
questions_list.append(Question('Какой город считается культурной столицей Италии?', 'Флоренция', 'Рим', 'Милан', 'Венеция'))
questions_list.append(Question('Какой знаменитый праздник отмечается в Индии и символизирует', '', '', '', ''))


app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory Card')
question = QLabel('Какой национальности не существует?')
click = QPushButton('Ответить')


RadioGroupBox = QGroupBox('Варианты ответов')
rbtn_1 = QRadioButton('Энцы')
rbtn_2 = QRadioButton('Смурфы')
rbtn_3 = QRadioButton('Чулымцы')
rbtn_4 = QRadioButton('Алеуты')
layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)
#панель с результатами
#RadioGroupBox.hide()

result_GroupBox = QGroupBox('Результат теста')
res1 = QLabel('Правильно, неправильно')
r_ans1 = QLabel('Правильный ответ')
layout_r_ans1 = QVBoxLayout()
layout_r_ans1.addWidget(res1)
layout_r_ans1.addWidget(r_ans1)

result_GroupBox.setLayout(layout_r_ans1)

layout1 = QHBoxLayout()
layout2 = QHBoxLayout()
layout3 = QHBoxLayout()

layout1.addWidget(question, alignment = Qt.AlignCenter)
layout2.addWidget(RadioGroupBox)

layout2.addWidget(result_GroupBox)
result_GroupBox.hide()

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)



def show_question():
    RadioGroupBox.show()
    result_GroupBox.hide()
    click.setText('Ответить')
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)

def show_result():
    RadioGroupBox.hide()
    result_GroupBox.show()
    click.setText('Следующий вопрос')

#def start_test():
#     if 'Ответить' == click.text():
#         show_result()
#     else:
#         show_question()

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    question.setText(q.question)
    res1.setText(q.right_answer)
    show_question()


def show_correct(res):
    res1.setText(res)
    show_result()

def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно')
        main_win.score += 1
        print('Статистика: \nВсего вопросов:', main_win.total, '\nПравильных ответов:', main_win.score)
        print('Рейтинг:', main_win.score / main_win.total * 100, '%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Неправильно')
            print('Рейтинг:', main_win.score / main_win.total * 100, '%')

def next_question():
    main_win.total += 1
    print('Статистика\n-Всего вопросов:', main_win.total, 'Правильных ответов:', main_win.score)
    nam_question = randint(0, len(questions_list) - 1)
    q2 = questions_list[nam_question]
    ask(q2)
   
def click_ok():
    if click.text() == 'Ответить':
        check_answer()
    else:
        next_question()

layout3.addStretch(1)
layout3.addWidget(click, stretch=3)
layout3.addStretch(1)

layout = QVBoxLayout()
layout.addLayout(layout1)
layout.addLayout(layout2)
layout.addLayout(layout3)
layout.setSpacing(5)

main_win.setLayout(layout)


main_win.nam_question = -1


click.clicked.connect(click_ok)
main_win.total = 0
main_win.score = 0
next_question()

main_win.show()
app.exec_()









