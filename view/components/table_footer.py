from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from view.assets import load_svg_pixmap
from view.formatting import fa_digits, fa_price


class TableFooter(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("FooterBar")
        self.setFixedHeight(48)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 0, 16, 0)
        layout.setSpacing(8)

        icon = QLabel()
        icon.setPixmap(load_svg_pixmap("box.svg", 16, 16, "#8E94BA"))
        icon.setFixedSize(16, 16)

        self.count_label = QLabel("نمایش ۰ از ۰ محصول")
        self.count_label.setObjectName("FooterText")

        self.value_label = QLabel("ارزش نمایش‌داده‌شده: ۰ تومان")
        self.value_label.setObjectName("FooterStrong")

        layout.addWidget(icon)
        layout.addWidget(self.count_label)
        layout.addStretch(1)
        layout.addWidget(self.value_label)

    def set_summary(self, visible_count, total_count, visible_value):
        self.count_label.setText(
            f"نمایش {fa_digits(visible_count)} از {fa_digits(total_count)} محصول"
        )
        self.value_label.setText(f"ارزش نمایش‌داده‌شده: {fa_price(visible_value)}")
