from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel

from view.formatting import fa_digits

LOW_STOCK_THRESHOLD = 5


class StatusBadge(QLabel):
    def __init__(self, stock=0, parent=None):
        super().__init__(parent)
        self.setObjectName("StockBadge")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.set_stock(stock)

    def set_stock(self, stock):
        stock = int(stock)
        if stock <= 0:
            state, text = "out", "ناموجود"
        elif stock <= LOW_STOCK_THRESHOLD:
            state, text = "low", f"کم • {fa_digits(stock)}"
        else:
            state, text = "in", f"موجود • {fa_digits(stock)}"
        self.setProperty("state", state)
        self.setText(text)
        self.style().unpolish(self)
        self.style().polish(self)
