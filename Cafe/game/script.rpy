# Переменные таймеров
define SHIFT_TIME = 60
define PATIENCE_MAX = 10

# Клиенты
define client_names = ["Ава", "Джая", "Рут", "Ксантея", "Дмитрий", "Веспер", "Анна", "Ренато", "Микаэль", "Радха", "Лэйн", "Луна", "Мейсса", "Айла", "Вера", "Одри", "Хлоя", "Эмбер", "Райна", "Ясмин"]
# Меню
define menu_items = ["Капучино", "Латте", "Американо", "Эспрессо", "Чизкейк", "Брауни", "Наполеон", "Тирамису"]
define item_files = {"Капучино": "cappuccino", "Латте": "latte", "Американо": "americano", "Эспрессо": "espresso", "Чизкейк": "cheesecake", "Брауни": "brownie", "Наполеон": "napoleon", "Тирамису": "tiramisu"}

# Прочие переменные
default score = 0
default time_left = 60
default patience = 10
default order = []
default selected = []
default satisfied_client = 0
default dissatisfied_client = 0
define TEXT_DARK = "#4a2a14"
default client_idx = -1
default client_name = ""
default client_img = "images/client_1.png"

# Поворот текста (для имени)
transform tilt(angle):
    rotate angle

# Функции
init python:
    import random

    # Отключение встроенных горячих клавиш
    for action in [
        "game_menu",
        "rollback",
        "rollforward",
        "skip",
        "toggle_skip",
        "fast_skip",
        "hide_windows",
        "screenshot",
        "self_voicing",
        "accessibility",
        "help",
        "focus_left",
        "focus_right",
        "focus_up",
        "focus_down",
    ]:
        config.keymap[action] = []

    config.keymap["button_select"] = ["mouseup_1"]
    config.keymap["dismiss"] = ["mouseup_1"]

    def new_order(): # Новый заказ
        global order, selected, patience, client_idx, client_name, client_img
        count = random.randint(1, 3)
        order = random.sample(menu_items, count)
        selected = []
        patience = PATIENCE_MAX

        others = [i for i in range(len(client_names)) if i != client_idx]
        client_idx = random.choice(others)
        client_name = client_names[client_idx]
        client_img = "images/client_%d.png" % (client_idx + 1)

    def toggle_item(name): # Клик по меню
        if name in selected:
            selected.remove(name)
        else:
            selected.append(name)

    def serve(): # Сдать заказ
        global score, satisfied_client, dissatisfied_client
        if sorted(selected) == sorted(order):
            renpy.sound.play("audio/cash.mp3")
            score += 10
            satisfied_client += 1
        else:
            renpy.sound.play("audio/wrong.mp3")
            score -= 5
            dissatisfied_client += 1
        new_order()

    def tick(): # Таймеры
        global time_left, patience, score, dissatisfied_client
        time_left -= 1
        patience -= 1
        if patience <= 0:
            renpy.sound.play("audio/wrong.mp3")
            score -= 5
            dissatisfied_client += 1
            new_order()
        if time_left <= 0:
            return True

    def fmt_time(t): # Формат таймера смены
        return "%d:%02d" % (t // 60, t % 60)

    def order_phrase(): # Реплика клиента
        names = [n.lower() for n in order]
        if len(names) == 1:
            s = names[0]
        else:
            s = ", ".join(names[:-1]) + " и " + names[-1]
        return "Мне пожалуйста " + s + "."

# Экран Кассы (Основной геймплей)
screen cashier():
    timer 1.0 repeat True action Function(tick)

    # Слои
    add "images/table_bg.jpg"
    add client_img xpos 1100 ypos 10
    add "images/ui_front.png" xpos 1035 ypos 612

    # Верхнее табло (Время и Очки)
    text "[fmt_time(time_left)]" xpos 310 ypos 40 size 50 color TEXT_DARK
    text "[score]" xpos 715 ypos 40 size 50 color TEXT_DARK

    # Диалоговое окно
    text client_name xcenter 1180 ycenter 675 size 44 color "#ffffff" at tilt(-4)
    text order_phrase() xpos 1110 ypos 735 xsize 680 size 46 color TEXT_DARK
    text "[patience]" xcenter 1835 ycenter 935 size 80 color TEXT_DARK

    # Меню кнопки
    for i, item in enumerate(menu_items):
        $ f = item_files[item]
        $ img = "images/%s_sel.png" % f if item in selected else "images/%s.png" % f
        imagebutton:
            xpos 108 + (i % 4) * 212
            ypos 400 + (i // 4) * 378
            idle img
            action Function(toggle_item, item)

    # Кнопка выдачи
    textbutton "Сдать заказ":
        xpos 1325
        ypos 905
        text_size 46
        text_color "#ffffff"
        text_hover_color "#ffd9a0"
        text_outlines [(3, "#000000", 0, 0)]
        action Function(serve)

# Экран с результатами
screen results():
    add Solid("#F3ECDD")
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 30
        text "Смена окончена!" size 70 color TEXT_DARK
        text "Итоговые очки: [score]" color TEXT_DARK
        text "Довольных клиентов: [satisfied_client]" color TEXT_DARK
        text "Недовольных клиентов: [dissatisfied_client]" color TEXT_DARK
        textbutton "Сыграть снова" action Jump("start") text_color TEXT_DARK text_hover_color "#C8742B"

# Запуск игры
label start:
    $ time_left = SHIFT_TIME
    $ score = 0
    $ satisfied_client = 0
    $ dissatisfied_client = 0
    $ new_order()
    call screen cashier
    call screen results
    return