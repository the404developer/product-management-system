import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication

from view.assets import load_icon
from view.styles.theme import get_stylesheet, pick_font_family
from view.windows.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

    font_family = pick_font_family()
    app.setFont(QFont(font_family, 10))
    app.setWindowIcon(load_icon("logo.svg", "#FFFFFF", 64))
    app.setStyleSheet(get_stylesheet(font_family))

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
