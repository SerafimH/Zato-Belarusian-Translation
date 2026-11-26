# Беларускі пераклад меню для Z.A.T.O. // I Love the World and Everything in It
# Афіцыйны правапіс (наркамаўка, 2008).

define config.language = "belarusian"

translate belarusian style pref_vbox:
    # Пашыраем калонкі налад, каб беларускія подпісы змяшчаліся ў адзін радок.
    xsize 340

translate belarusian style help_label:
    # Пашыраем левую калонку кіравання для назваў кнопак мышы і геймпада.
    xsize 300

translate belarusian strings:

    # --- Назва гульні (загаловак акна і экран цітраў) ---
    old "Z.A.T.O. // I Love the World and Everything in It"
    new "З.А.Т.О. // Я люблю свет і ўсё, што ў ім ёсць"

    # --- Хуткае меню (quick_menu) ---
    old "BACK"
    new "НАЗАД"

    old "LOG"
    new "ЖУРНАЛ"

    old "SKIP"
    new "ПРОПУСК"

    old "AUTO"
    new "АЎТА"

    old "SAVE"
    new "ЗАХАВАЦЬ"

    old "Q.SAVE"
    new "Х.ЗАХАВ."

    old "Q.LOAD"
    new "Х.ЗАГРУЗ."

    old "SETTINGS"
    new "НАЛАДЫ"

    # Хуткае меню (сэнсарны варыянт)
    old "Back"
    new "Назад"

    old "Skip"
    new "Пропуск"

    old "Auto"
    new "Аўта"

    old "Menu"
    new "Меню"

    # --- Галоўнае меню і навігацыя (navigation / game_menu / album) ---
    old "START"
    new "ПАЧАЦЬ"

    old "LOAD"
    new "ЗАГРУЗІЦЬ"

    old "GALLERY"
    new "ГАЛЕРЭЯ"

    old "END REPLAY"
    new "ЗАВЯРШЫЦЬ ПАЎТОР"

    old "TITLE"
    new "ГАЛОЎНАЕ МЕНЮ"

    old "CREDITS"
    new "ЦІТРЫ"

    old "CONTROLS"
    new "КІРАВАННЕ"

    old "QUIT"
    new "ВЫЙСЦІ"

    old "RETURN"
    new "НАЗАД"

    # --- Выбар эпізоду (jumpepisode) ---
    old "JUMP EPISODE"
    new "ВЫБАР ЭПІЗОДУ"

    old "EPISODE 1: IRA"
    new "ЭПІЗОД 1: ІРА"

    old "EPISODE 2: MARINA"
    new "ЭПІЗОД 2: МАРЫНА"

    old "EPISODE 3: ASYA"
    new "ЭПІЗОД 3: АСЯ"

    # --- Цітры (about) ---
    old "Version [config.version!t]\n"
    new "Версія [config.version!t]\n"

    old "{size=+10}STORY, ART, GAME:{/size} \nFerry (Nopanamaman) \n\n{size=+10}ROYALTY-FREE MUSIC BY:{/size} \nAbstraction (sourced from itch.io) \nKirk Osamayo (sourced from Free Music Archive) \nOleg Mazur (sourced from Free Music Archive) \nJulia Felix (sourced from Free Music Archive) \nWELC0MEИ0 (sourced from Free Music Archive) \n\n{size=+10}INTRO THEME:{/size} \nOut of Love (Instrumental Version) by SCENE\n\n{size=+10}CREDITS THEME:{/size} \nGolf by Jay Varton\n\n{size=+10}VOICE:{/size} \nВоробушек\n\n{size=+10}BETA TESTING, PROOFREADING:{/size} \nAda Adorabbbit, Chives5000, DripMC (Corrode), Воробушек, Some Guy TM"
    new "{size=+10}СЮЖЭТ, ГРАФІКА, ГУЛЬНЯ:{/size} \nFerry (Nopanamaman) \n\n{size=+10}МУЗЫКА ПАД СВАБОДНАЙ ЛІЦЭНЗІЯЙ:{/size} \nAbstraction (з itch.io) \nKirk Osamayo (з Free Music Archive) \nOleg Mazur (з Free Music Archive) \nJulia Felix (з Free Music Archive) \nWELC0MEИ0 (з Free Music Archive) \n\n{size=+10}ТЭМА ЎСТУПУ:{/size} \nOut of Love (Instrumental Version) — SCENE\n\n{size=+10}ТЭМА ЦІТРАЎ:{/size} \nGolf — Jay Varton\n\n{size=+10}АГУЧВАННЕ:{/size} \nВоробушек\n\n{size=+10}БЕТА-ТЭСТАВАННЕ, КАРЭКТУРА:{/size} \nAda Adorabbbit, Chives5000, DripMC (Corrode), Воробушек, Some Guy TM"

    # --- Захаванне і загрузка (file_slots) ---
    old "PAGE {}"
    new "СТАРОНКА {}"

    old "AUTO SAVES"
    new "АЎТАЗАХАВАННІ"

    old "QUICK SAVES"
    new "ХУТКІЯ ЗАХАВАННІ"

    old "{#file_time}%A, %B %d %Y, %H:%M"
    new "{#file_time}%A, %d %B %Y, %H:%M"

    old "{#auto_page}A"
    new "{#auto_page}А"

    old "{#quick_page}Q"
    new "{#quick_page}Х"

    # --- Налады (preferences) ---
    old "DISPLAY"
    new "ЭКРАН"

    old "Window"
    new "У акне"

    old "Fullscreen"
    new "На ўвесь экран"

    old "Unseen Text"
    new "Непрачытаны тэкст"

    old "After Choices"
    new "Пасля выбараў"

    old "Transitions"
    new "Пераходы"

    old "TEXT SPEED"
    new "ХУТКАСЦЬ ТЭКСТУ"

    old "AUTO-FORWARD TIME"
    new "ЧАС АЎТАЧЫТАННЯ"

    old "MUSIC VOLUME"
    new "ГУЧНАСЦЬ МУЗЫКІ"

    old "SFX VOLUME"
    new "ГУЧНАСЦЬ ЭФЕКТАЎ"

    old "VOICE VOLUME"
    new "ГУЧНАСЦЬ ГОЛАСУ"

    old "Test"
    new "Праверка"

    old "MUTE ALL"
    new "ВЫКЛЮЧЫЦЬ УВЕСЬ ГУК"

    # --- Журнал (history) ---
    old "The log is empty."
    new "Журнал пусты."

    # --- Кіраванне (help) ---
    old "Keyboard"
    new "Клавіятура"

    old "Mouse"
    new "Мыш"

    old "Gamepad"
    new "Геймпад"

    old "{b}Space"
    new "{b}Прабел"

    old "{b}Arrow Keys"
    new "{b}Стрэлкі"

    old "Advances dialogue and activates the interface."
    new "Працягвае дыялог і актывуе элементы інтэрфейсу."

    old "Advances dialogue without selecting choices."
    new "Працягвае дыялог без выбару варыянтаў."

    old "Navigate the interface."
    new "Навігацыя ў інтэрфейсе."

    old "Accesses the game menu."
    new "Адкрывае гульнявое меню."

    old "Skips dialogue while held down."
    new "Прапускае дыялог, пакуль утрымліваецца."

    old "Toggles dialogue skipping."
    new "Пераключае пропуск дыялогу."

    old "Shows the log."
    new "Паказвае журнал."

    old "Rolls forward to later dialogue."
    new "Пераходзіць наперад да наступных рэплік."

    old "Hides the user interface."
    new "Хавае інтэрфейс карыстальніка."

    old "Takes a screenshot."
    new "Робіць здымак экрана."

    old "Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}."
    new "Пераключае дапаможнае {a=https://www.renpy.org/l/voicing}самаагучванне{/a}."

    old "Opens the accessibility menu."
    new "Адкрывае меню даступнасці."

    old "{b}Left Click"
    new "{b}Левая кнопка"

    old "{b}Middle Click"
    new "{b}Сярэдняя кнопка"

    old "{b}Right Click"
    new "{b}Правая кнопка"

    old "{b}Mouse Wheel Up"
    new "{b}Кола мышы ўверх"

    old "{b}Mouse Wheel Down"
    new "{b}Кола мышы ўніз"

    old "{b}Right Trigger\nA/Bottom Button"
    new "{b}Правы курок\nA / Ніжняя кнопка"

    old "{b}Left Trigger\nLeft Shoulder"
    new "{b}Левы курок\nЛевы бампер"

    old "{b}Right Shoulder"
    new "{b}Правы бампер"

    old "{b}D-Pad, Sticks"
    new "{b}Крыжавіна, стыкі"

    old "{b}Y/Top Button"
    new "{b}Y / Верхняя кнопка"

    old "Calibrate"
    new "Адкалібраваць"

    # --- Пацвярджэнне і індыкатар пропуску (confirm / skip_indicator) ---
    old "YES"
    new "ТАК"

    old "NO"
    new "НЕ"

    old "SKIPPING..."
    new "ПРОПУСК..."

    # --- Дыялогі пацвярджэння (renpy/common/00gui.rpy) ---
    old "Are you sure?"
    new "Вы ўпэўнены?"

    old "Are you sure you want to delete this save?"
    new "Вы ўпэўнены, што хочаце выдаліць гэтае захаванне?"

    old "Are you sure you want to overwrite your save?"
    new "Вы ўпэўнены, што хочаце перазапісаць захаванне?"

    old "Loading will lose unsaved progress.\nAre you sure you want to do this?"
    new "Пры загрузцы незахаваны прагрэс будзе страчаны.\nВы ўпэўнены, што хочаце гэта зрабіць?"

    old "Are you sure you want to quit?"
    new "Вы ўпэўнены, што хочаце выйсці?"

    old "Are you sure you want to return to the main menu?\nThis will lose unsaved progress."
    new "Вы ўпэўнены, што хочаце вярнуцца ў галоўнае меню?\nНезахаваны прагрэс будзе страчаны."

    old "Are you sure you want to end the replay?"
    new "Вы ўпэўнены, што хочаце завяршыць паўтор?"

    old "Are you sure you want to begin skipping?"
    new "Вы ўпэўнены, што хочаце пачаць пропуск?"

    old "Are you sure you want to skip to the next choice?"
    new "Вы ўпэўнены, што хочаце прапусціць да наступнага выбару?"

    old "Are you sure you want to skip unseen dialogue to the next choice?"
    new "Вы ўпэўнены, што хочаце прапусціць непрачытаны дыялог да наступнага выбару?"

    # --- Дні тыдня, месяцы і паведамленні файлаў (renpy/common/00action_file.rpy) ---
    old "{#weekday}Monday"
    new "{#weekday}Панядзелак"

    old "{#weekday}Tuesday"
    new "{#weekday}Аўторак"

    old "{#weekday}Wednesday"
    new "{#weekday}Серада"

    old "{#weekday}Thursday"
    new "{#weekday}Чацвер"

    old "{#weekday}Friday"
    new "{#weekday}Пятніца"

    old "{#weekday}Saturday"
    new "{#weekday}Субота"

    old "{#weekday}Sunday"
    new "{#weekday}Нядзеля"

    old "{#weekday_short}Mon"
    new "{#weekday_short}Пн"

    old "{#weekday_short}Tue"
    new "{#weekday_short}Аў"

    old "{#weekday_short}Wed"
    new "{#weekday_short}Ср"

    old "{#weekday_short}Thu"
    new "{#weekday_short}Чц"

    old "{#weekday_short}Fri"
    new "{#weekday_short}Пт"

    old "{#weekday_short}Sat"
    new "{#weekday_short}Сб"

    old "{#weekday_short}Sun"
    new "{#weekday_short}Нд"

    old "{#month}January"
    new "{#month}студзеня"

    old "{#month}February"
    new "{#month}лютага"

    old "{#month}March"
    new "{#month}сакавіка"

    old "{#month}April"
    new "{#month}красавіка"

    old "{#month}May"
    new "{#month}траўня"

    old "{#month}June"
    new "{#month}чэрвеня"

    old "{#month}July"
    new "{#month}ліпеня"

    old "{#month}August"
    new "{#month}жніўня"

    old "{#month}September"
    new "{#month}верасня"

    old "{#month}October"
    new "{#month}кастрычніка"

    old "{#month}November"
    new "{#month}лістапада"

    old "{#month}December"
    new "{#month}снежня"

    old "{#month_short}Jan"
    new "{#month_short}студз."

    old "{#month_short}Feb"
    new "{#month_short}лют."

    old "{#month_short}Mar"
    new "{#month_short}сак."

    old "{#month_short}Apr"
    new "{#month_short}крас."

    old "{#month_short}May"
    new "{#month_short}траў."

    old "{#month_short}Jun"
    new "{#month_short}чэрв."

    old "{#month_short}Jul"
    new "{#month_short}ліп."

    old "{#month_short}Aug"
    new "{#month_short}жн."

    old "{#month_short}Sep"
    new "{#month_short}вер."

    old "{#month_short}Oct"
    new "{#month_short}кастр."

    old "{#month_short}Nov"
    new "{#month_short}ліст."

    old "{#month_short}Dec"
    new "{#month_short}снеж."

    old "%b %d, %H:%M"
    new "%d %b, %H:%M"

    old "Save slot %s: [text]"
    new "Захаваць у слот %s: [text]"

    old "Load slot %s: [text]"
    new "Загрузіць са слота %s: [text]"

    old "Delete slot [text]"
    new "Выдаліць слот [text]"

    old "File page auto"
    new "Старонка аўтазахаванняў"

    old "File page quick"
    new "Старонка хуткіх захаванняў"

    old "File page [text]"
    new "Старонка файлаў [text]"

    old "Page {}"
    new "Старонка {}"

    old "Automatic saves"
    new "Аўтазахаванні"

    old "Quick saves"
    new "Хуткія захаванні"

    old "Next file page."
    new "Наступная старонка файлаў."

    old "Previous file page."
    new "Папярэдняя старонка файлаў."

    old "Quick save complete."
    new "Хуткае захаванне выканана."

    old "Quick save."
    new "Хуткае захаванне."

    old "Quick load."
    new "Хуткая загрузка."

    # --- Здымкі экрана і бібліятэка (00keymap.rpy / 00library.rpy) ---
    old "Failed to save screenshot as %s."
    new "Не ўдалося захаваць здымак экрана як %s."

    old "Saved screenshot as %s."
    new "Здымак экрана захаваны як %s."

    old "Skip Mode"
    new "Рэжым пропуску"

    old "This program contains free software under a number of licenses, including the MIT License and GNU Lesser General Public License. A complete list of software, including links to full source code, can be found {a=https://www.renpy.org/l/license}here{/a}."
    new "Гэтая праграма змяшчае свабоднае праграмнае забеспячэнне пад шэрагам ліцэнзій, у тым ліку MIT License і GNU Lesser General Public License. Поўны спіс праграм разам са спасылкамі на зыходны код можна знайсці {a=https://www.renpy.org/l/license}тут{/a}."

    # --- Меню даступнасці (Shift+A, renpy/common/00accessibility.rpy) ---
    old "Self-voicing disabled."
    new "Самаагучванне выключана."

    old "Clipboard voicing enabled. "
    new "Агучванне ў буфер абмену ўключана. "

    old "Self-voicing enabled. "
    new "Самаагучванне ўключана. "

    old "bar"
    new "паласа"

    old "selected"
    new "выбрана"

    old "viewport"
    new "вобласць прагляду"

    old "horizontal scroll"
    new "гарызантальная прагортка"

    old "vertical scroll"
    new "вертыкальная прагортка"

    old "activate"
    new "актываваць"

    old "deactivate"
    new "дэактываваць"

    old "increase"
    new "павялічыць"

    old "decrease"
    new "паменшыць"

    old "Font Override"
    new "Замена шрыфту"

    old "Default"
    new "Прадвызначаны"

    old "Text Size Scaling"
    new "Маштаб памеру тэксту"

    old "Reset"
    new "Скінуць"

    old "Line Spacing Scaling"
    new "Міжрадковы інтэрвал"

    old "High Contrast Text"
    new "Высокакантрасны тэкст"

    old "Enable"
    new "Уключыць"

    old "Disable"
    new "Выключыць"

    old "Self-Voicing"
    new "Самаагучванне"

    old "Off"
    new "Выключана"

    old "Text-to-speech"
    new "Сінтэз маўлення"

    old "Clipboard"
    new "Буфер абмену"

    old "Debug"
    new "Дэбаг"

    old "Self-Voicing Volume Drop"
    new "Прыглушэнне гуку пры агучванні"

    old "The options on this menu are intended to improve accessibility. They may not work with all games, and some combinations of options may render the game unplayable. This is not an issue with the game or engine. For the best results when changing fonts, try to keep the text size the same as it originally was."
    new "Налады ў гэтым меню прызначаны для паляпшэння даступнасці. Яны могуць працаваць не ва ўсіх гульнях, а некаторыя спалучэнні параметраў могуць зрабіць гульню непрыдатнай для праходжання. Гэта не з'яўляецца памылкай гульні ці рухавіка. Для найлепшага выніку пры змене шрыфту старайцеся пакідаць яго памер такім жа, якім ён быў першапачаткова."

    old "Return"
    new "Назад"

    # --- Галерэя (renpy/common/00gallery.rpy) ---
    old "Image [index] of [count] locked."
    new "Выява [index] з [count] заблакавана."

    old "prev"
    new "папяр."

    old "next"
    new "наст."

    old "slideshow"
    new "слайд-шоу"

    old "return"
    new "назад"

    # --- Каліброўка геймпада (renpy/common/00gamepad.rpy) ---
    old "Select Gamepad to Calibrate"
    new "Выберыце геймпад для каліброўкі"

    old "No Gamepads Available"
    new "Няма даступных геймпадаў"

    old "Calibrating [name] ([i]/[total])"
    new "Каліброўка [name] ([i]/[total])"

    old "Press or move the '[control!s]' [kind]."
    new "Націсніце або пасуньце «[control!s]» ([kind])."

    old "Skip (A)"
    new "Прапусціць (A)"

    old "Back (B)"
    new "Назад (B)"

    # --- Меню адмалёўкі (Shift+G, renpy/common/00gltest.rpy) ---
    old "Renderer"
    new "Рэжым адмалёўкі"

    old "Automatically Choose"
    new "Выбіраць аўтаматычна"

    old "Force GL Renderer"
    new "Прымусовы GL"

    old "Force ANGLE Renderer"
    new "Прымусовы ANGLE"

    old "Force GLES Renderer"
    new "Прымусовы GLES"

    old "Force GL2 Renderer"
    new "Прымусовы GL2"

    old "Force ANGLE2 Renderer"
    new "Прымусовы ANGLE2"

    old "Force GLES2 Renderer"
    new "Прымусовы GLES2"

    old "Enable (No Blocklist)"
    new "Уключыць (без спісу блакавання)"

    old "Powersave"
    new "Энергазберажэнне"

    old "Framerate"
    new "Частата кадраў"

    old "Screen"
    new "Экран"

    old "Tearing"
    new "Разрывы кадраў"

    old "Changes will take effect the next time this program is run."
    new "Змены набудуць моц пры наступным запуску праграмы."

    old "Quit"
    new "Выйсці"

    old "Performance Warning"
    new "Папярэджанне пра прадукцыйнасць"

    old "This computer is using software rendering."
    new "Гэты камп'ютар выкарыстоўвае праграмную адмалёўку."

    old "This game requires use of GL2 that can't be initialised."
    new "Гэтая гульня патрабуе GL2, які не ўдалося запусціць."

    old "This computer has a problem displaying graphics: [problem]."
    new "На гэтым камп'ютары ўзнікла праблема з адлюстраваннем графікі: [problem]."

    old "Its graphics drivers may be out of date or not operating correctly. This can lead to slow or incorrect graphics display."
    new "Магчыма, драйверы відэакарты састарэлі або працуюць няправільна. Гэта можа прывесці да павольнага або няправільнага адлюстравання графікі."

    old "The {a=edit:1:log.txt}log.txt{/a} file may contain information to help you determine what is wrong with your computer."
    new "Файл {a=edit:1:log.txt}log.txt{/a} можа змяшчаць звесткі, якія дапамогуць вызначыць прычыну праблемы."

    old "More details on how to fix this can be found in the {a=[url]}documentation{/a}."
    new "Падрабязней пра тое, як гэта выправіць, можна даведацца ў {a=[url]}дакументацыі{/a}."

    old "Continue, Show this warning again"
    new "Працягнуць і паказаць гэтае папярэджанне зноў"

    old "Continue, Don't show warning again"
    new "Працягнуць і больш не паказваць папярэджанне"

    old "Change render options"
    new "Змяніць налады адмалёўкі"

    # --- Апісанні налад для самаагучвання (renpy/common/00preferences.rpy) ---
    old "display"
    new "экран"

    old "transitions"
    new "пераходы"

    old "skip transitions"
    new "прапускаць пераходы"

    old "video sprites"
    new "відэаспрайты"

    old "show empty window"
    new "паказваць пустое акно"

    old "text speed"
    new "хуткасць тэксту"

    old "joystick"
    new "джойсцік"

    old "joystick..."
    new "джойсцік..."

    old "skip"
    new "пропуск"

    old "skip unseen [text]"
    new "прапускаць непрачытаны [text]"

    old "skip unseen text"
    new "прапускаць непрачытаны тэкст"

    old "begin skipping"
    new "пачаць пропуск"

    old "after choices"
    new "пасля выбараў"

    old "skip after choices"
    new "прапускаць пасля выбараў"

    old "auto-forward time"
    new "час аўтачытання"

    old "auto-forward"
    new "аўтачытанне"

    old "Auto forward"
    new "Аўтачытанне"

    old "auto-forward after click"
    new "аўтачытанне пасля націску"

    old "automatic move"
    new "аўтаматычны рух"

    old "wait for voice"
    new "чакаць агучвання"

    old "voice sustain"
    new "не перарываць агучванне"

    old "self voicing"
    new "самаагучванне"

    old "self voicing volume drop"
    new "прыглушэнне гуку пры агучванні"

    old "clipboard voicing"
    new "агучванне ў буфер абмену"

    old "debug voicing"
    new "дэбаг агучвання"

    old "emphasize audio"
    new "вылучаць аўдыя"

    old "rollback side"
    new "бок вяртання"

    old "gl powersave"
    new "энергазберажэнне GL"

    old "gl framerate"
    new "частата кадраў GL"

    old "gl tearing"
    new "разрывы кадраў GL"

    old "font transform"
    new "замена шрыфту"

    old "font size"
    new "памер шрыфту"

    old "font line spacing"
    new "міжрадковы інтэрвал"

    old "system cursor"
    new "сістэмны курсор"

    old "renderer menu"
    new "меню адмалёўкі"

    old "accessibility menu"
    new "меню даступнасці"

    old "high contrast text"
    new "высокакантрасны тэкст"

    old "audio when minimized"
    new "гук у згорнутым акне"

    old "main volume"
    new "агульная гучнасць"

    old "music volume"
    new "гучнасць музыкі"

    old "sound volume"
    new "гучнасць эфектаў"

    old "voice volume"
    new "гучнасць голасу"

    old "mute main"
    new "выключыць агульны гук"

    old "mute music"
    new "выключыць музыку"

    old "mute sound"
    new "выключыць эфекты"

    old "mute voice"
    new "выключыць голас"

    old "mute all"
    new "выключыць увесь гук"

    old "Clipboard voicing enabled. Press 'shift+C' to disable."
    new "Агучванне ў буфер абмену ўключана. Націсніце 'shift+C', каб выключыць."

    old "Self-voicing would say \"[renpy.display.tts.last]\". Press 'alt+shift+V' to disable."
    new "Самаагучванне прамовіла б «[renpy.display.tts.last]». Націсніце 'alt+shift+V', каб выключыць."

    old "Self-voicing enabled. Press 'v' to disable."
    new "Самаагучванне ўключана. Націсніце 'v', каб выключыць."
