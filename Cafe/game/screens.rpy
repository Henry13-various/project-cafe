init offset = -1

# Музыка в главном меню
define config.main_menu_music = "audio/menu.mp3"

# Цвета
define TEXT_DARK = "#4a2a14"
define MENU_COLOR = "#4d2614"

# Поворот текста (для имени)
transform tilt(angle):
    rotate angle


style default:
    properties gui.text_properties()
    language gui.language

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")
    background None

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

screen main_menu():
    tag menu

    add "images/main_menu.png"

    textbutton "Начать смену":
        xpos 66
        ypos 380
        text_size 52
        text_color MENU_COLOR
        text_hover_color "#c8742b"
        action Start()

    textbutton "Как играть?":
        xpos 66
        ypos 455
        text_size 52
        text_color MENU_COLOR
        text_hover_color "#c8742b"
        action ShowMenu("how_to_play")

    textbutton "Об игре":
        xpos 66
        ypos 530
        text_size 52
        text_color MENU_COLOR
        text_hover_color "#c8742b"
        action ShowMenu("about")

screen how_to_play():

    tag menu
    modal True

    default show_text = True

    add "images/tutor.png"

    if show_text:

        add Solid("#000000cc")

        vbox:
            xpos 210
            ypos 80
            xsize 1500
            spacing 35

            text "Как играть?":
                size 75
                color "#f3ecdc"

            text "К стойке подходит клиент и называет заказ в диалоговом окне." style "how_text"

            text "В меню, нажимайте на карточки позиций, чтобы выбрать их. Повторное нажатие снимает выбор." style "how_text"

            text "Когда нужные позиции выбраны, нажмите «Сдать заказ». \nВерный заказ приносит 10 очков, неверный отнимает 5." style "how_text"

            text "У каждого клиента есть терпение (Время ожидания). \nКогда оно доходит до нуля, клиент уходит, и вы теряете 5 очков." style "how_text"

            text "Смена длится ограниченное время. \nВаша цель - набрать как можно больше очков за отведённое время." style "how_text"

            text "Всё управление осуществляется мышкой, клавиатура не нужна." style "how_text"

    hbox:
        xalign 0.9
        yalign 0.97
        spacing 60

        textbutton "Назад":
            style "how_button"
            text_style "how_button_text"
            action Return()

        textbutton ("Скрыть" if show_text else "Показать"):
            style "how_button"
            text_style "how_button_text"
            action ToggleScreenVariable("show_text")

style how_text:
    size 42
    color "#f3ecdc"

style how_button:
    background Solid("#4d2816")
    hover_background Solid("#7a5f4c")
    xsize 280
    padding (30, 8)

style how_button_text:
    size 42
    color "#f3ecdc"
    xalign 0.5

screen about():

    tag menu
    modal True

    add Solid("#523620")

    vbox:
        xpos 210
        ypos 80
        xsize 1500
        spacing 35

        text "Об игре":
            size 75
            color "#f3ecdc"

        text "Эта игра - наш проект по дисциплине 'ТЕХНОЛОГИЯ РАЗРАБОТКИ ПРОГРАММНОГО ОБЕСПЕЧЕНИЯ'." style "how_text"

        text "Состав команды, студенты группы ИП-308: \nСлободян Илья, Потапов Павел, Прохорова Мария." style "how_text"

        text "Создано с помощью Ren'Py [renpy.version_only].\n\n[renpy.license!t]" style "how_text"

    textbutton "Назад":
        xalign 0.5
        yalign 0.97
        style "how_button"
        text_style "how_button_text"
        action Return()

screen confirm(message, yes_action, no_action):

    modal True
    zorder 200
    style_prefix "confirm"

    add Solid("#000000b3")

    key "game_menu" action no_action

    frame:
        background Solid("#7b624c")
        padding (6, 6)
        xalign 0.5
        yalign 0.5

        frame:
            background Solid("#f4eddd")
            padding (60, 60)

            vbox:
                xalign 0.5
                yalign 0.5
                spacing 45

                label _(message):
                    style "confirm_prompt"
                    xalign 0.5

                hbox:
                    xalign 0.5
                    spacing 150

                    textbutton _("Да") action yes_action
                    textbutton _("Нет") action no_action

style confirm_prompt is gui_prompt

style confirm_prompt_text is gui_prompt_text

style confirm_button is gui_medium_button

style confirm_button_text is gui_medium_button_text

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")
    background None

style confirm_button_text:
    properties gui.text_properties("confirm_button")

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

    # Меню позиции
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