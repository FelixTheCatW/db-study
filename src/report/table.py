from functools import wraps
from sqlite3 import Cursor

import utils.colors as colors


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

    def print_data(self, data: list, cols: [str] = None):
        if not cols:
            self.print_data_wo_header(data)
            return

        cols_to_perform = min(len(data[0]), len(cols)) if data else len(cols)

        col_width = [len(col) + 2 for col in cols[:cols_to_perform]]

        if data and data[0]:
            for i in range(cols_to_perform):
                a = max(self._get_length(d[i]) for d in data)
                col_width[i] = max(col_width[i], a)

        head_presentation = [
            cols[i].center(col_width[i]) for i in range(cols_to_perform)
        ]

        thead = colors.black + colors.blue + "|".join(head_presentation) + colors.reset

        print(thead)

        if data and data[0]:
            for i, d in enumerate(data):
                bg_color = colors.BG256.gray5 if i % 2 == 0 else colors.black

                color = colors.white

                if self.high_light != [] and any(hl for hl in self.high_light if hl(d)):
                    color = self.highlight_color

                row_presentation = [
                    self._to_padded(d[j], col_width[j]) for j in range(cols_to_perform)
                ]

                row = bg_color + color + "|".join(row_presentation) + colors.reset

                print(row)
        else:
            bg_color = colors.BG256.gray5
            color = colors.white
            print(bg_color + color + "Нет записей".center(sum(col_width)))

    def print_data_wo_header(self, data: list):
        cols_to_perform = len(data[0])
        col_width = [self._get_length(d) for d in data[0]]

        for i in range(cols_to_perform):
            a = max(self._get_length(d[i]) + 1 for d in data)
            col_width[i] = max(col_width[i], a)

        if data and data[0]:
            for i, d in enumerate(data):
                bg_color = colors.BG256.gray5 if i % 2 == 0 else colors.black

                color = colors.white

                if self.high_light != [] and any(hl for hl in self.high_light if hl(d)):
                    color = self.highlight_color

                row_presentation = [
                    self._to_padded(d[j], col_width[j]) for j in range(cols_to_perform)
                ]

                row = bg_color + color + "|".join(row_presentation) + colors.reset

                print(row)

    def print(self, cursor: Cursor):
        if not cursor:
            return

        cols = [desc[0] for desc in cursor.description]
        data = cursor.fetchall()
        self.print_data(data, cols)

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
