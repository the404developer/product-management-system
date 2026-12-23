
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame


class PlaceholderPage(QWidget):

    def __init__(self, title, description):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)

        heading = QLabel(title)
        heading.setObjectName("PageTitle")

        panel = QFrame()
        panel.setObjectName("Panel")

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(25, 25, 25, 25)

        message = QLabel(description)
        message.setObjectName("Muted")
        message.setWordWrap(True)

        panel_layout.addWidget(message)

        layout.addWidget(heading)
        layout.addWidget(panel)
        layout.addStretch()
