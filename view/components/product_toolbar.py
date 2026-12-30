from PyQt6.QtCore import QEvent, QPoint, QSize, Qt, pyqtSignal
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QLineEdit, QMenu, QPushButton, QWidget
)

from view.assets import load_icon, load_svg_pixmap


class SearchBox(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("SearchBox")
        self.setFixedHeight(50)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 0, 10, 0)
        layout.setSpacing(10)

        icon = QLabel()
        icon.setObjectName("SearchIcon")
        icon.setFixedSize(18, 18)
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setPixmap(load_svg_pixmap("search", 18, 18, "#7E84A8"))

        self.input = QLineEdit()
        self.input.setObjectName("SearchField")
        self.input.setPlaceholderText("جستجو در محصولات...")
        self.input.setClearButtonEnabled(True)
        self.input.setAlignment(
            Qt.AlignmentFlag.AlignRight
            | Qt.AlignmentFlag.AlignAbsolute
            | Qt.AlignmentFlag.AlignVCenter
        )
        palette = self.input.palette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor("#6F769C"))
        self.input.setPalette(palette)
        self.input.installEventFilter(self)

        layout.addWidget(icon)
        layout.addWidget(self.input, 1)

    def eventFilter(self, obj, event):
        if obj is self.input and event.type() in (
            QEvent.Type.FocusIn, QEvent.Type.FocusOut
        ):
            self.setProperty("focused", event.type() == QEvent.Type.FocusIn)
            self.style().unpolish(self)
            self.style().polish(self)
        return super().eventFilter(obj, event)


class StatusFilter(QPushButton):
    filter_changed = pyqtSignal(list)

    OPTIONS = (
        ("همه موارد", ("available", "unavailable"), "#9B7BFF"),
        ("موجود", ("available",), "#4BE0B4"),
        ("ناموجود", ("unavailable",), "#FF8FA8"),
    )

    def __init__(self):
        super().__init__()
        self.setObjectName("FilterButton")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setIcon(load_icon("filter", "#B7BCDD", 18))
        self.setIconSize(QSize(18, 18))
        self.setFixedWidth(168)
        self.setMinimumHeight(50)

        self.menu = QMenu(self)
        self.menu.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self._entries = []
        for title, statuses, color in self.OPTIONS:
            action = self.menu.addAction(load_icon("dot", color, 14), title)
            action.triggered.connect(
                lambda checked=False, t=title, s=statuses: self._select(t, s)
            )
            self._entries.append((action, title, statuses))

        self._selected = ["available", "unavailable"]
        self.setText("همه موارد")
        self.clicked.connect(self._open_menu)

    def _open_menu(self):
        menu_width = self.menu.sizeHint().width()
        x = max(0, self.width() - menu_width)
        self.menu.popup(self.mapToGlobal(QPoint(x, self.height() + 6)))

    def _select(self, title, statuses):
        changed = set(statuses) != set(self._selected)
        self._selected = list(statuses)
        self.setText(title)
        if changed:
            self.filter_changed.emit(self._selected.copy())

    def set_selection(self, statuses):
        statuses = tuple(statuses)
        for action, title, option_statuses in self._entries:
            if set(option_statuses) == set(statuses) or not statuses:
                self._selected = list(option_statuses)
                self.setText(title)
                return

    def selected_statuses(self):
        return self._selected.copy()


class ProductToolbar(QWidget):
    search_changed = pyqtSignal(str)
    filter_changed = pyqtSignal(list)
    add_requested = pyqtSignal()

    def __init__(self, add_button_text="افزودن محصول"):
        super().__init__()
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        self.search_box = SearchBox()
        self.search_input = self.search_box.input
        self.search_input.textChanged.connect(self.search_changed.emit)

        self.filter_button = StatusFilter()
        self.filter_button.filter_changed.connect(self.filter_changed.emit)

        self.add_button = QPushButton(add_button_text)
        self.add_button.setObjectName("PrimaryButton")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.setIcon(load_icon("plus", "#FFFFFF", 18))
        self.add_button.setIconSize(QSize(18, 18))
        self.add_button.setFixedWidth(172)
        self.add_button.setMinimumHeight(50)
        self.add_button.clicked.connect(self.add_requested.emit)

        layout.addWidget(self.search_box, 1)
        layout.addWidget(self.filter_button)
        layout.addWidget(self.add_button)

    def set_search_text(self, text):
        if self.search_input.text() == text:
            return
        self.search_input.blockSignals(True)
        self.search_input.setText(text)
        self.search_input.blockSignals(False)

    def set_selection(self, statuses):
        self.filter_button.set_selection(statuses)

    def reset(self):
        self.set_search_text("")
        self.set_selection(["available", "unavailable"])
