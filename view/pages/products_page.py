from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel

from view.components.product_table import ProductTable
from view.components.product_toolbar import ProductToolbar
from view.components.table_footer import TableFooter


class ProductsPage(QWidget):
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

        title = QLabel("مدیریت محصولات")
        title.setObjectName("PageTitle")
        subtitle = QLabel("فهرست کامل محصولات ثبت‌شده")
        subtitle.setObjectName("SubTitle")
        layout.addWidget(title)
        layout.addWidget(subtitle)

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
        visible_value = sum(
            int(p.get("price", 0)) * int(p.get("stock", 0))
            for p in visible_products
        )
        self.footer.set_summary(
            len(visible_products), len(all_products), visible_value
        )
