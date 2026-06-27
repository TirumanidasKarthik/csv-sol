from dataclasses import dataclass


@dataclass
class ViewState:
    row: int = 0
    col: int = 0
    top_row: int = 0
    left_col: int = 0
    start_row: int = 0

    def move_down(self, step: int = 1) -> None:
        self.row += step

    def move_up(self, step: int = 1) -> None:
        self.row = max(0, self.row - step)

    def move_right(self, step: int = 1) -> None:
        self.col += step

    def move_left(self, step: int = 1) -> None:
        self.col = max(0, self.col - step)

    def clamp(self, max_rows: int, max_cols: int) -> None:
        self.row = max(0, min(self.row, max_rows - 1))
        self.col = max(0, min(self.col, max_cols - 1))

    def page_forward(self, page_size: int) -> None:
        self.start_row = max(0, self.start_row + page_size)

    def page_backward(self, page_size: int) -> None:
        self.start_row = max(0, self.start_row - page_size)
