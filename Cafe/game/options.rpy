define config.name = _("Cafe")
define config.version = "1.2"
define build.name = "Cafe"
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.save_directory = "Cafe-1797574984"
define config.window_icon = "images/window_icon.png"
define config.enter_yesno_transition = dissolve
define config.exit_yesno_transition = dissolve
init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.documentation('*.html')
    build.documentation('*.txt')
