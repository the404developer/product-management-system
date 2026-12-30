from PyQt6.QtCore import QSize, Qt, pyqtSignal
from PyQt6.QtGui import QBrush, QColor, QFont
from PyQt6.QtWidgets import (
    QAbstractItemView, QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
)

from view.assets import load_icon, load_svg_pixmap, rounded_pixmap
from view.components.status_badge import StatusBadge
from view.formatting import fa_digits, fa_number

COL_INDEX = 0
COL_IMAGE = 1
COL_NAME = 2
COL_PRICE = 3
COL_STOCK = 4
COL_ACTIONS = 5


def _cell_widget(layout):
    container = QWidget()
    container.setObjectName("CellWidget")
    container.setLayout(layout)
    return container


class ProductTable(QTableWidget):
    edit_requested = pyqtSignal(dict)
    delete_requested = pyqtSignal(dict)

    def __init__(self):
        super().__init__(0, 6)
        self.setObjectName("ProductTable")
        self.setHorizontalHeaderLabels(
            ["ردیف", "تصویر", "نام محصول", "قیمت (تومان)", "موجودی", "عملیات"]
        )
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.setAlternatingRowColors(True)
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setShowGrid(False)
        self.setWordWrap(False)
        self.verticalHeader().setVisible(False)
        self.verticalHeader().setDefaultSectionSize(74)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        table_font = self.font()
        table_font.setPixelSize(14)
        self.setFont(table_font)

        header = self.horizontalHeader()
        header.setFixedHeight(48)
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setHighlightSections(False)
        header_font = self.font()
        header_font.setPixelSize(12)
        header_font.setBold(True)
        header.setFont(header_font)

        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(COL_INDEX, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(COL_IMAGE, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(COL_STOCK, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(COL_ACTIONS, QHeaderView.ResizeMode.Fixed)
        self.setColumnWidth(COL_INDEX, 58)
        self.setColumnWidth(COL_IMAGE, 78)
        self.setColumnWidth(COL_STOCK, 124)
        self.setColumnWidth(COL_ACTIONS, 108)

        self._build_empty_overlay()

    def _build_empty_overlay(self):
        self._empty_overlay = QWidget(self.viewport())
        self._empty_overlay.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        layout = QVBoxLayout(self._empty_overlay)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        illustration = QLabel()
        illustration.setAlignment(Qt.AlignmentFlag.AlignCenter)
        illustration.setPixmap(load_svg_pixmap("empty.svg", 210, 162, "#FFFFFF"))

        title = QLabel("محصولی پیدا نشد")
        title.setObjectName("EmptyTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("عبارت جستجو یا فیلتر را تغییر دهید.")
        subtitle.setObjectName("EmptySub")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(illustration)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        self._empty_overlay.hide()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._empty_overlay.setGeometry(self.viewport().rect())

    def set_products(self, products):
        self.setRowCount(len(products))

        for row, product in enumerate(products):
            stock = int(product.get("stock", 0))
            price = int(product.get("price", 0))

            number = QTableWidgetItem(fa_digits(row + 1))
            number.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            number.setForeground(QBrush(QColor("#8E94BA")))
            self.setItem(row, COL_INDEX, number)

            image_label = QLabel()
            image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            image_label.setPixmap(
                rounded_pixmap(product.get("image"), 50, 13)
            )
            image_layout = QHBoxLayout()
            image_layout.setContentsMargins(0, 0, 0, 0)
            image_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            image_layout.addWidget(image_label)
            self.setCellWidget(row, COL_IMAGE, _cell_widget(image_layout))

            name_label = QLabel(product.get("name", ""))
            name_label.setObjectName("ProductName")
            name_label.setAlignment(
                Qt.AlignmentFlag.AlignRight
                | Qt.AlignmentFlag.AlignAbsolute
                | Qt.AlignmentFlag.AlignVCenter
            )
            name_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

            code_label = QLabel(f"ارزش انبار: {fa_number(price * stock)} تومان")
            code_label.setObjectName("ProductCode")
            code_label.setAlignment(
                Qt.AlignmentFlag.AlignRight
                | Qt.AlignmentFlag.AlignAbsolute
                | Qt.AlignmentFlag.AlignVCenter
            )
            code_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

            name_layout = QVBoxLayout()
            name_layout.setContentsMargins(4, 0, 4, 0)
            name_layout.setSpacing(0)
            name_layout.addStretch(1)
            name_layout.addWidget(name_label)
            name_layout.addWidget(code_label)
            name_layout.addStretch(1)
            self.setCellWidget(row, COL_NAME, _cell_widget(name_layout))

            price_item = QTableWidgetItem(fa_number(price))
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            price_item.setForeground(QBrush(QColor("#E9EBFA")))
            price_font = QFont(self.font())
            price_font.setBold(True)
            price_item.setFont(price_font)
            self.setItem(row, COL_PRICE, price_item)

            badge = StatusBadge(stock)
            stock_layout = QHBoxLayout()
            stock_layout.setContentsMargins(0, 0, 0, 0)
            stock_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            stock_layout.addWidget(badge)
            self.setCellWidget(row, COL_STOCK, _cell_widget(stock_layout))

            actions_layout = QHBoxLayout()
            actions_layout.setContentsMargins(0, 0, 0, 0)
            actions_layout.setSpacing(8)
            actions_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            actions_layout.addWidget(self._action_button(
                "EditButton", "edit.svg", "#CDBFFF", "ویرایش محصول", "edit_requested", product
            ))
            actions_layout.addWidget(self._action_button(
                "DeleteButton", "trash.svg", "#FF9AB0", "حذف محصول", "delete_requested", product
            ))
            self.setCellWidget(row, COL_ACTIONS, _cell_widget(actions_layout))

        has_rows = bool(products)
        self._empty_overlay.setVisible(not has_rows)
        if not has_rows:
            self._empty_overlay.setGeometry(self.viewport().rect())
            self._empty_overlay.raise_()

    def _action_button(self, object_name, icon_name, color, tooltip, signal_name, product):
        button = QPushButton()
        button.setObjectName(object_name)
        button.setFixedSize(36, 36)
        button.setIconSize(QSize(17, 17))
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        button.setToolTip(tooltip)
        button.setAccessibleName(tooltip)
        button.setIcon(load_icon(icon_name, color, 17))

        signal = getattr(self, signal_name)
        button.clicked.connect(lambda checked=False, p=product: signal.emit(p))
        return button
