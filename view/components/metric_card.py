
from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel


class MetricCard(QFrame):

    def __init__(self, title, value, icon, accent):
        super().__init__()

        self.setObjectName("MetricCard")
        self.setMinimumHeight(145)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        header = QHBoxLayout()

        icon_label = QLabel(icon)
        icon_label.setStyleSheet(
            f"color: {accent}; font-size: 22px; font-weight: bold;"
        )

        title_label = QLabel(title)
        title_label.setObjectName("Muted")

        header.addWidget(icon_label)
        header.addWidget(title_label)
        header.addStretch()

        self.value_label = QLabel(str(value))
        self.value_label.setObjectName("MetricValue")

        layout.addLayout(header)
        layout.addWidget(self.value_label)

    def set_value(self, value):
        self.value_label.setText(str(value))
