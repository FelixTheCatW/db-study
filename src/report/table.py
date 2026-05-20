from functools import wraps

from utils import colors


class TableFormatter:
    def __init__(self):
        self.high_light: [] = []
        self.highlight_color = colors.yellow

    def with_highlight(self, condition):
        self.high_light.append(self.safe_call()(condition))
        return self

    def with_highlight_color(self, color_code):
        self.highlight_color = color_code
        return self

    def print_data(self, data: list, cols: [str]):
        col_width = [len(col) + 2 for col in cols]

        for i in range(len(data[0])):
            a = max(self._get_length(d[i]) for d in data)
            col_width[i] = max(col_width[i], a)

        print(col_width)

        head_presentation = [c.center(col_width[i]) for i, c in enumerate(cols)]

        thead = colors.black + colors.blue + "|" + "|".join(head_presentation) + "|" + colors.reset

        print(thead)

        for i, d in enumerate(data):
            bg_color = colors.BG256.gray5 if i % 2 == 0 else colors.black

            color = ""

            if self.high_light != [] and any(hl for hl in self.high_light if hl(d)):
                color = self.highlight_color

            row_presentation = [
                self._to_padded(val, col_width[j]) for j, val in enumerate(d)
            ]

            row = (
                bg_color + color + "|" + "|".join(row_presentation) + "|" + colors.reset
            )

            print(row)

    def _get_length(self, val):

        if val is None:
            return

        if isinstance(val, bytes):
            return len(val)

        if isinstance(val, str):
            return len(val)

        if isinstance(val, int):
            return len(str(val))

        if isinstance(val, float):
            return len(f"{val:.2f}")

        return len(str(val))

    def _to_padded(self, val, width):

        if val is None:
            return "NULL".ljust(width)

        if isinstance(val, bytes):
            return val.hex().ljust(width)

        if isinstance(val, str):
            return val.ljust(width)

        if isinstance(val, int):
            return str(val).rjust(width)

        if isinstance(val, float):
            return f"{val:>{width}.2f}"

        return str(val).ljust(width)

    def safe_call(self, default=False):
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    return default

            return wrapper

        return decorator
