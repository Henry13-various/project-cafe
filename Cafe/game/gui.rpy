init offset = -2
init python:
    gui.init(1920, 1080)
define config.check_conflicting_properties = True
define gui.accent_color = '#442918'
define gui.idle_color = '#707070'
define gui.hover_color = '#442918'
define gui.selected_color = '#555555'
define gui.insensitive_color = '#7070707f'
define gui.text_color = '#404040'
define gui.interface_text_color = '#404040'
define gui.text_font = "fonts/crooker.otf"
define gui.interface_text_font = "fonts/crooker.otf"
define gui.text_size = 33
define gui.interface_text_size = 33
define gui.label_text_size = 36
define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(6, 6, 6, 6)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0
define gui.confirm_button_text_xalign = 0.5
define gui.language = "unicode"

init python:
    @gui.variant
    def small():
        gui.text_size = 45
        gui.interface_text_size = 45
        gui.button_text_size = 45
        gui.label_text_size = 51
