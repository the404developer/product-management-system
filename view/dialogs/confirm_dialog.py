from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
)

from view.assets import load_icon, load_svg_pixmap, rounded_pixmap


class ConfirmDialog(QDialog):
    def __init__(
        self,
        parent=None,
        title="حذف محصول",
        message="",
        confirm_text="حذف",
        icon_name="trash.svg",
        icon_color="#FF8FA8",
        danger=True,
    ):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setFixedWidth(410)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 22)
        layout.setSpacing(18)

        top = QHBoxLayout()
        top.setSpacing(14)

        icon_box = QLabel()
        icon_box.setObjectName("WarnIcon")
        icon_box.setFixedSize(52, 52)
        icon_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_box.setPixmap(load_svg_pixmap(icon_name, 24, 24, icon_color))

        text_col = QVBoxLayout()
        text_col.setSpacing(6)
        title_label = QLabel(title)
        title_label.setObjectName("DialogTitle")
        message_label = QLabel(message)
        message_label.setObjectName("Muted")
        message_label.setWordWrap(True)
        text_col.addWidget(title_label)
        text_col.addWidget(message_label)

        top.addWidget(icon_box, 0, Qt.AlignmentFlag.AlignTop)
        top.addLayout(text_col, 1)
        layout.addLayout(top)

        buttons = QHBoxLayout()
        buttons.setSpacing(10)
        confirm = QPushButton(confirm_text)
        confirm.setObjectName("DangerButton" if danger else "PrimaryButton")
        confirm.setCursor(Qt.CursorShape.PointingHandCursor)
        confirm.setIcon(load_icon(icon_name, "#FFFFFF", 17))
        confirm.clicked.connect(self.accept)

        cancel = QPushButton("انصراف")
        cancel.setObjectName("SecondaryButton")
        cancel.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel.clicked.connect(self.reject)
        cancel.setDefault(True)

        buttons.addWidget(confirm)
        buttons.addWidget(cancel)
        buttons.addStretch(1)
        layout.addLayout(buttons)

        cancel.setFocus()

    @classmethod
    def ask(
        cls,
        parent,
        title,
        message,
        confirm_text="حذف",
        icon_name="trash.svg",
        icon_color="#FF8FA8",
        danger=True,
    ):
        dialog = cls(
            parent, title, message, confirm_text,
            icon_name=icon_name, icon_color=icon_color, danger=danger
        )
        return dialog.exec() == QDialog.DialogCode.Accepted
