
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QTableWidget,
    QTableWidgetItem, QHeaderView, QFrame,
    QMessageBox
)

from view.dialogs.product_dialog import ProductDialog
from view.api.api_client import APIError


def fa_number(value):
    return str(value).translate(
        str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
    )


class ProductsPage(QWidget):

    def __init__(self, api):
        super().__init__()

        self.api = api
        self.products = []

        self.build_ui()
        self.load_products()

    def build_ui(self):

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 25, 30, 25)
        root.setSpacing(20)

        header = QHBoxLayout()

        titles = QVBoxLayout()

        title = QLabel("مدیریت محصولات")
        title.setObjectName("PageTitle")

        subtitle = QLabel(
            "مدیریت، ثبت و بررسی موجودی محصولات"
        )
        subtitle.setObjectName("Muted")

        titles.addWidget(title)
        titles.addWidget(subtitle)

        header.addLayout(titles)
        header.addStretch()

        refresh = QPushButton("به‌روزرسانی")
        refresh.clicked.connect(self.load_products)

        add = QPushButton("+ ثبت محصول")
        add.setObjectName("PrimaryButton")
        add.clicked.connect(self.add_product)

        header.addWidget(refresh)
        header.addWidget(add)

        root.addLayout(header)

        toolbar = QHBoxLayout()

        self.search = QLineEdit()
        self.search.setPlaceholderText(
            "جست‌وجوی نام محصول..."
        )
        self.search.textChanged.connect(self.filter_products)

        self.count_label = QLabel("۰ محصول")
        self.count_label.setObjectName("Muted")

        toolbar.addWidget(self.count_label)
        toolbar.addStretch()
        toolbar.addWidget(self.search)

        root.addLayout(toolbar)

        panel = QFrame()
        panel.setObjectName("Panel")

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(16, 16, 16, 16)

        section = QLabel("فهرست محصولات")
        section.setObjectName("SectionTitle")

        panel_layout.addWidget(section)

        self.table = QTableWidget(0, 5)

        self.table.setHorizontalHeaderLabels([
            "شناسه",
            "نام محصول",
            "قیمت (تومان)",
            "موجودی",
            "وضعیت"
        ])

        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)
        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(55)
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.ResizeToContents
        )
        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        header.setSectionResizeMode(
            2, QHeaderView.ResizeMode.ResizeToContents
        )
        header.setSectionResizeMode(
            3, QHeaderView.ResizeMode.ResizeToContents
        )
        header.setSectionResizeMode(
            4, QHeaderView.ResizeMode.ResizeToContents
        )

        panel_layout.addWidget(self.table)

        root.addWidget(panel, 1)

    def load_products(self):

        try:
            self.products = self.api.get_products()
            self.show_products(self.products)

        except APIError as error:
            QMessageBox.warning(
                self,
                "خطا در دریافت اطلاعات",
                str(error)
            )

    def show_products(self, products):

        self.table.setRowCount(0)

        for product in products:

            row = self.table.rowCount()
            self.table.insertRow(row)

            values = [
                fa_number(product["id"]),
                product["name"],
                fa_number(f"{float(product['price']):,.0f}"),
                fa_number(product["stock"])
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                self.table.setItem(row, column, item)

            stock = int(product["stock"])

            if stock == 0:
                status = "ناموجود"
                color = "#FB7185"
            elif stock <= 5:
                status = "موجودی محدود"
                color = "#FBBF24"
            else:
                status = "موجود"
                color = "#34D399"

            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(
                Qt.AlignmentFlag.AlignCenter
            )
            status_item.setForeground(
                __import__(
                    "PyQt6.QtGui",
                    fromlist=["QColor"]
                ).QColor(color)
            )

            self.table.setItem(row, 4, status_item)

        self.count_label.setText(
            f"{fa_number(len(products))} محصول"
        )

    def filter_products(self, text):

        query = text.strip().casefold()

        filtered = [
            product for product in self.products
            if query in product["name"].casefold()
        ]

        self.show_products(filtered)

    def add_product(self):

        dialog = ProductDialog(self)

        if dialog.exec():

            try:
                data = dialog.product_data

                self.api.create_product(
                    name=data["name"],
                    price=data["price"],
                    stock=data["stock"]
                )

                self.load_products()

                QMessageBox.information(
                    self,
                    "ثبت موفق",
                    "محصول با موفقیت ثبت شد."
                )

            except APIError as error:

                QMessageBox.warning(
                    self,
                    "خطا در ثبت محصول",
                    str(error)
                )
