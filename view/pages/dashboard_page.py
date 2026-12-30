from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel
)

from view.assets import load_svg_pixmap
from view.components.metric_card import MetricCard
from view.components.product_table import ProductTable
from view.components.product_toolbar import ProductToolbar
from view.components.table_footer import TableFooter
from view.formatting import fa_digits, fa_number, fa_price


class DashboardPage(QWidget):
    add_requested = pyqtSignal()
    search_changed = pyqtSignal(str)
    filter_changed = pyqtSignal(list)
    edit_requested = pyqtSignal(dict)
    delete_requested = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        heading = QVBoxLayout()
        heading.setSpacing(4)

        title_row = QHBoxLayout()
        title_row.setSpacing(8)
        greeting = QLabel("سلام، مدیر عزیز")
        greeting.setObjectName("GreetingTitle")
        sparkle = QLabel()
        sparkle.setPixmap(load_svg_pixmap("sparkle.svg", 24, 24, "#F5C84B"))
        sparkle.setFixedSize(24, 24)
        title_row.addWidget(greeting)
        title_row.addWidget(sparkle, 0, Qt.AlignmentFlag.AlignVCenter)
        title_row.addStretch(1)

        subtitle = QLabel("به پنل مدیریت محصولات خوش آمدید؛ وضعیت انبار را از این‌جا پیگیری کنید.")
        subtitle.setObjectName("SubTitle")

        heading.addLayout(title_row)
        heading.addWidget(subtitle)
        layout.addLayout(heading)

        cards = QHBoxLayout()
        cards.setSpacing(16)
        self.total_card = MetricCard(
            "تعداد کل محصولات", "layers.svg", "#1FA98C", "#2BD3A5", "total"
        )
        self.value_card = MetricCard(
            "ارزش کل موجودی", "coins.svg", "#7B5BF0", "#A98BFF", "value"
        )
        self.empty_card = MetricCard(
            "محصولات ناموجود", "alert.svg", "#E0456E", "#FF7A9C", "empty"
        )
        cards.addWidget(self.total_card, 1)
        cards.addWidget(self.value_card, 1)
        cards.addWidget(self.empty_card, 1)
        layout.addLayout(cards)

        self.toolbar = ProductToolbar()
        self.toolbar.search_changed.connect(self.search_changed.emit)
        self.toolbar.filter_changed.connect(self.filter_changed.emit)
        self.toolbar.add_requested.connect(self.add_requested.emit)
        layout.addWidget(self.toolbar)

        self.table = ProductTable()
        self.table.edit_requested.connect(self.edit_requested.emit)
        self.table.delete_requested.connect(self.delete_requested.emit)
        layout.addWidget(self.table, 1)

        self.footer = TableFooter()
        layout.addWidget(self.footer)

    def update_products(self, all_products, visible_products):
        self.table.set_products(visible_products)

        total = len(all_products)
        out_of_stock = sum(
            1 for p in all_products if int(p.get("stock", 0)) <= 0
        )
        available = total - out_of_stock
        total_value = sum(
            int(p.get("price", 0)) * int(p.get("stock", 0))
            for p in all_products
        )
        visible_value = sum(
            int(p.get("price", 0)) * int(p.get("stock", 0))
            for p in visible_products
        )

        self.total_card.set_value(
            fa_number(total), f"{fa_digits(available)} محصول موجود"
        )
        self.value_card.set_value(
            fa_price(total_value), "بر اساس قیمت × موجودی"
        )
        self.empty_card.set_value(
            fa_number(out_of_stock),
            "همه محصولات موجودند" if out_of_stock == 0 else "نیاز به تأمین دارد"
        )
        self.footer.set_summary(
            len(visible_products), total, visible_value
        )
