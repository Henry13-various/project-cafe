# Переменные таймеров
define SHIFT_TIME = 60
define PATIENCE_MAX = 10

define config.main_menu_music = "audio/menu.mp3"

# Результаты, штампы
define RANK_S = 100
define RANK_A = 70
define RANK_B = 40
define NUM_COLOR = "#51351f"
define BTN_COLOR = "#39200f"
define stamp_files = {"S": "images/stamp_s.png", "A": "images/stamp_a.png", "B": "images/stamp_b.png", "C": "images/stamp_c.png"}
define stamp_pos = {"S": (150, 671), "A": (138, 674), "B": (259, 665), "C": (639, 704)}

# Клиенты
define client_names = ["Ава", "Джая", "Рут", "Ксантея", "Дмитрий", "Веспер", "Анна", "Ренато", "Микаэль", "Радха", "Лэйн", "Луна", "Мейсса", "Айла", "Вера", "Одри", "Хлоя", "Эмбер", "Райна", "Ясмин"]
define request_templates = ["Мне пожалуйста {}.", "Здравствуйте! Можно {}?", "Добрый день! Мне {}, пожалуйста.", "Будьте добры, {}.", "Можно мне {}?", "Если не сложно, {}.", "Мне, пожалуйста, {}. Спасибо!",
"Привет! Мне {}, пожалуйста.", "Хочу {}, пожалуйста.", "Мне бы {}.", "Возьму {}.", "Давайте {}!", "Ну что, мне {}.", "О, отлично! Мне {}, пожалуйста.", "Дайте, пожалуйста, {}.", "Мне {}, я немного спешу.", 
"Быстро, пожалуйста: {}.", "Мне {} с собой, пожалуйста.", "Хмм... {}, пожалуйста.", "Так... дайте подумать... {}.", "Пожалуй, возьму {}.", "Что бы такого... Ладно, {}."]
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
define MENU_COLOR = "#4d2614"
default client_idx = -1
default client_name = ""
default client_img = "images/client_1.png"
default order_template = "Мне пожалуйста {}."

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
        global order, selected, patience, client_idx, client_name, client_img, order_template
        count = random.randint(1, 3)
        order = random.sample(menu_items, count)
        selected = []
        patience = PATIENCE_MAX

        others = [i for i in range(len(client_names)) if i != client_idx]
        client_idx = random.choice(others)
        client_name = client_names[client_idx]
        client_img = "images/client_%d.png" % (client_idx + 1)
        order_template = random.choice(request_templates)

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

    def order_phrase():
        names = [n.lower() for n in order]
        if len(names) == 1:
            s = names[0]
        else:
            s = ", ".join(names[:-1]) + " и " + names[-1]
        return order_template.format(s)

    def get_rank():
        if score >= RANK_S:
            return "S"
        if score >= RANK_A:
            return "A"
        if score >= RANK_B:
            return "B"
        return "C"

# Экран Кассы (Основной геймплей)
screen cashier():
    if not renpy.get_screen("pause_menu"):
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

    # Пауза
    imagebutton:
        xpos 1776
        ypos 655
        idle "images/pause.png"
        action Show("pause_menu", transition=dissolve)

# Пауза
screen pause_menu():

    modal True
    zorder 100

    add Solid("#000000b3")

    frame:
        background Solid("#f3ecdc")
        xalign 0.5
        yalign 0.5
        padding (60, 50)

        vbox:
            spacing 25

            textbutton ("Музыка: Выкл" if preferences.get_mute("music") else "Музыка: Вкл"):
                style "pause_button"
                text_style "how_button_text"
                action Preference("music mute", "toggle")

            textbutton ("Звуки: Выкл" if preferences.get_mute("sfx") else "Звуки: Вкл"):
                style "pause_button"
                text_style "how_button_text"
                action Preference("sound mute", "toggle")

            textbutton "Как играть?":
                style "pause_button"
                text_style "how_button_text"
                action ShowMenu("how_to_play")

            textbutton "Закончить смену досрочно":
                style "pause_button"
                text_style "how_button_text"
                background Solid("#a61c2b")
                hover_background Solid("#c4303f")
                action [Hide("pause_menu"), Return()]

            textbutton "Продолжить":
                style "pause_button"
                text_style "how_button_text"
                action Hide("pause_menu", transition=dissolve)


style pause_button is how_button:
    xsize 700

# Экран с результатами
screen results():
    key "K_ESCAPE" action Quit(confirm=True)

    $ rank = get_rank()
    $ served = satisfied_client + dissatisfied_client

    add "images/results_bg.png"

    text "[served]" xpos 750 ypos 235 size 70 color NUM_COLOR
    text "[satisfied_client]" xpos 798 ypos 355 size 70 color NUM_COLOR
    text "[dissatisfied_client]" xpos 798 ypos 440 size 70 color NUM_COLOR
    text "[score]" xpos 562 ypos 575 size 70 color NUM_COLOR

    add stamp_files[rank] xpos stamp_pos[rank][0] ypos stamp_pos[rank][1]

    textbutton "сыграть снова":
        xpos 1100
        ypos 905
        text_size 52
        text_color BTN_COLOR
        text_hover_color "#c8742b"
        action Jump("start")

    textbutton "в меню":
        xpos 1606
        ypos 905
        text_size 52
        text_color BTN_COLOR
        text_hover_color "#c8742b"
        action MainMenu(confirm=False)

# Запуск игры
label start:
    $ time_left = SHIFT_TIME
    $ score = 0
    $ satisfied_client = 0
    $ dissatisfied_client = 0
    $ new_order()
    play music "audio/bgm.mp3" fadein 1.0 loop volume 0.5 if_changed
    call screen cashier with dissolve
    stop music fadeout 0.5
    play sound "audio/bell.mp3" volume 0.8
    call screen results
    return