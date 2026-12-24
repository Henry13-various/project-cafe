# Переменные таймеров
define SHIFT_TIME = 60
define PATIENCE_MAX = 10

# Результаты, штампы
define RANK_S = 100
define RANK_A = 70
define RANK_B = 40
define NUM_COLOR = "#51351f"
define BTN_COLOR = "#39200f"
define stamp_files = {"S": "images/stamp_s.png", "A": "images/stamp_a.png", "B": "images/stamp_b.png", "C": "images/stamp_c.png"}
define stamp_pos = {"S": (150, 671), "A": (138, 674), "B": (259, 665), "C": (639, 704)}

# Клиенты имена
define client_names = ["Ава", "Джая", "Рут", "Ксантея", "Дмитрий", "Веспер", "Анна", "Ренато", "Микаэль", "Радха", "Лэйн", "Луна", "Мейсса", "Айла", "Вера", "Одри", "Хлоя", "Эмбер", "Райна", "Ясмин"]

# Клиенты фразы
define request_templates = ["Мне пожалуйста {}.", "Здравствуйте! Можно {}?", "Добрый день! Мне {}, пожалуйста.", "Будьте добры, {}.", "Можно мне {}?", "Если не сложно, {}.", "Мне, пожалуйста, {}. Спасибо!",
"Привет! Мне {}, пожалуйста.", "Хочу {}, пожалуйста.", "Мне бы {}.", "Возьму {}.", "Давайте {}!", "Ну что, мне {}.", "О, отлично! Мне {}, пожалуйста.", "Дайте, пожалуйста, {}.", "Мне {}, я немного спешу.", 
"Быстро, пожалуйста: {}.", "Мне {} с собой, пожалуйста.", "Хмм... {}, пожалуйста.", "Так... дайте подумать... {}.", "Пожалуй, возьму {}.", "Что бы такого... Ладно, {}."]

# Позиции в меню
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
default client_idx = -1
default client_name = ""
default client_img = "images/client_1.png"
default order_template = "Мне пожалуйста {}."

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

    def toggle_item(name): # Клик по позиции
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

    def order_phrase(): # Диалоговое окно
        names = [n.lower() for n in order]
        if len(names) == 1:
            s = names[0]
        else:
            s = ", ".join(names[:-1]) + " и " + names[-1]
        return order_template.format(s)

    def get_rank(): # Оценка очков
        if score >= RANK_S:
            return "S"
        if score >= RANK_A:
            return "A"
        if score >= RANK_B:
            return "B"
        return "C"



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