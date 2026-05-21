# colors.py
# Расширенная палитра для терминала (ANSI)

# ---------- Стили текста ----------
class Style:
    reset = "\033[0m"
    bold = "\033[1m"
    dim = "\033[2m"
    italic = "\033[3m"
    underline = "\033[4m"
    blink = "\033[5m"
    reverse = "\033[7m"
    hidden = "\033[8m"
    strike = "\033[9m"


# ---------- Цвета текста (обычные) ----------
class FG:
    black = "\033[30m"
    red = "\033[31m"
    green = "\033[32m"
    yellow = "\033[33m"
    blue = "\033[34m"
    magenta = "\033[35m"
    cyan = "\033[36m"
    white = "\033[37m"
    default = "\033[39m"


# ---------- Яркие цвета текста ----------
class FG_Bright:
    black = "\033[90m"
    red = "\033[91m"
    green = "\033[92m"
    yellow = "\033[93m"
    blue = "\033[94m"
    magenta = "\033[95m"
    cyan = "\033[96m"
    white = "\033[97m"


# ---------- Цвета фона (обычные) ----------
class BG:
    black = "\033[40m"
    red = "\033[41m"
    green = "\033[42m"
    yellow = "\033[43m"
    blue = "\033[44m"
    magenta = "\033[45m"
    cyan = "\033[46m"
    white = "\033[47m"
    default = "\033[49m"


# ---------- Яркие цвета фона ----------
class BG_Bright:
    black = "\033[100m"
    red = "\033[101m"
    green = "\033[102m"
    yellow = "\033[103m"
    blue = "\033[104m"
    magenta = "\033[105m"
    cyan = "\033[106m"
    white = "\033[107m"


# ---------- 256 цветов (популярные серые и оттенки) ----------
class FG256:
    # Grayscale (232-255)
    gray0 = "\033[38;5;232m"
    gray1 = "\033[38;5;233m"
    gray2 = "\033[38;5;234m"
    gray3 = "\033[38;5;235m"
    gray4 = "\033[38;5;236m"
    gray5 = "\033[38;5;237m"
    gray6 = "\033[38;5;238m"
    gray7 = "\033[38;5;239m"
    gray8 = "\033[38;5;240m"
    gray9 = "\033[38;5;241m"
    gray10 = "\033[38;5;242m"
    gray11 = "\033[38;5;243m"
    gray12 = "\033[38;5;244m"
    gray13 = "\033[38;5;245m"
    gray14 = "\033[38;5;246m"
    gray15 = "\033[38;5;247m"
    gray16 = "\033[38;5;248m"
    gray17 = "\033[38;5;249m"
    gray18 = "\033[38;5;250m"
    gray19 = "\033[38;5;251m"
    gray20 = "\033[38;5;252m"
    gray21 = "\033[38;5;253m"
    gray22 = "\033[38;5;254m"
    gray23 = "\033[38;5;255m"

    # Несколько цветов по номерам
    orange = "\033[38;5;208m"
    purple = "\033[38;5;129m"
    pink = "\033[38;5;199m"
    brown = "\033[38;5;94m"
    lime = "\033[38;5;118m"
    teal = "\033[38;5;30m"


class BG256:
    gray0 = "\033[48;5;232m"
    gray1 = "\033[48;5;233m"
    gray2 = "\033[48;5;234m"
    gray3 = "\033[48;5;235m"
    gray4 = "\033[48;5;236m"
    gray5 = "\033[48;5;237m"
    gray6 = "\033[48;5;238m"
    gray7 = "\033[48;5;239m"
    gray8 = "\033[48;5;240m"
    gray9 = "\033[48;5;241m"
    gray10 = "\033[48;5;242m"
    gray11 = "\033[48;5;243m"
    gray12 = "\033[48;5;244m"
    gray13 = "\033[48;5;245m"
    gray14 = "\033[48;5;246m"
    gray15 = "\033[48;5;247m"
    gray16 = "\033[48;5;248m"
    gray17 = "\033[48;5;249m"
    gray18 = "\033[48;5;250m"
    gray19 = "\033[48;5;251m"
    gray20 = "\033[48;5;252m"
    gray21 = "\033[48;5;253m"
    gray22 = "\033[48;5;254m"
    gray23 = "\033[48;5;255m"

    orange = "\033[48;5;208m"
    purple = "\033[48;5;129m"


# ---------- Удобные синонимы (для быстрого доступа) ----------
red = FG_Bright.red
green = FG_Bright.green
yellow = FG_Bright.yellow
blue = FG_Bright.blue
gray = FG256.gray8
cyan = FG_Bright.cyan
magenta = FG_Bright.magenta
white = FG_Bright.white
black = FG.black
reset = Style.reset

bg_red = BG_Bright.red
bg_green = BG_Bright.green
bg_yellow = BG_Bright.yellow
bg_blue = BG_Bright.blue
bg_gray = BG256.gray7
bg_cyan = BG_Bright.cyan
bg_magenta = BG_Bright.magenta
bg_white = BG_Bright.white
bg_black = BG.black


# ---------- Функция для создания RGB цветов (True Color) ----------
def rgb(r, g, b):
    """Возвращает ANSI код для 24-битного цвета текста."""
    return f"\033[38;2;{r};{g};{b}m"


def bg_rgb(r, g, b):
    """Возвращает ANSI код для 24-битного цвета фона."""
    return f"\033[48;2;{r};{g};{b}m"
