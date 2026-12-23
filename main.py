
import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from view.windows.main_window import MainWindow
from view.styles.theme import APP_STYLESHEET


def main():

    app = QApplication(sys.argv)

    app.setApplicationName("سیستم مدیریت محصولات")
    app.setLayoutDirection(
        Qt.LayoutDirection.RightToLeft
    )

    app.setFont(QFont("Vazirmatn", 10))
    app.setStyleSheet(APP_STYLESHEET)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
