from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QLabel

from view.assets import load_svg_pixmap


class MetricCard(QFrame):
    def __init__(self, title, icon_name, gradient_start, gradient_end, kind=""):
        super().__init__()
        self.setObjectName("MetricCard")
        self.setProperty("kind", kind)
        self.setMinimumHeight(128)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(16)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        label_align = (
            Qt.AlignmentFlag.AlignRight
            | Qt.AlignmentFlag.AlignAbsolute
            | Qt.AlignmentFlag.AlignVCenter
        )

        title_label = QLabel(title)
        title_label.setObjectName("MetricTitle")
        title_label.setAlignment(label_align)

        self.value_label = QLabel("۰")
        self.value_label.setObjectName("MetricValue")
        self.value_label.setAlignment(label_align)

        self.sub_label = QLabel("")
        self.sub_label.setObjectName("MetricSub")
        self.sub_label.setAlignment(label_align)

        text_layout.addWidget(title_label)
        text_layout.addWidget(self.value_label)
        text_layout.addWidget(self.sub_label)
        text_layout.addStretch()

        icon = QLabel()
        icon.setObjectName("MetricIcon")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(58, 58)
        icon.setPixmap(load_svg_pixmap(icon_name, 28, 28, "#FFFFFF"))
        icon.setStyleSheet(
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
            f"stop:0 {gradient_start}, stop:1 {gradient_end}); border-radius: 18px;"
        )

        layout.addLayout(text_layout, 1)
        layout.addWidget(icon, 0, Qt.AlignmentFlag.AlignVCenter)

    def set_value(self, value, subtitle=None):
        text = str(value)
        compact = len(text) > 12
        if self.value_label.property("compact") != compact:
            self.value_label.setProperty("compact", compact)
            self.value_label.style().unpolish(self.value_label)
            self.value_label.style().polish(self.value_label)
        self.value_label.setText(text)
        if subtitle is not None:
            self.sub_label.setText(subtitle)
