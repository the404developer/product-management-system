
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QLabel, QLineEdit,
    QSpinBox, QPushButton, QHBoxLayout, QMessageBox
)
from decimal import Decimal, InvalidOperation


class ProductDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("ثبت محصول")
        self.setMinimumWidth(420)

        self.product_data = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        title = QLabel("افزودن محصول جدید")
        title.setObjectName("PageTitle")
        layout.addWidget(title)

        layout.addWidget(QLabel("نام محصول"))

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("نام محصول را وارد کنید")
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("قیمت (تومان)"))

        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("قیمت محصول")
        layout.addWidget(self.price_input)

        layout.addWidget(QLabel("موجودی"))

        self.stock_input = QSpinBox()
        self.stock_input.setRange(0, 2_000_000_000)
        layout.addWidget(self.stock_input)

        buttons = QHBoxLayout()

        cancel = QPushButton("انصراف")
        save = QPushButton("ثبت محصول")
        save.setObjectName("PrimaryButton")

        cancel.clicked.connect(self.reject)
        save.clicked.connect(self.save_product)

        buttons.addWidget(cancel)
        buttons.addWidget(save)

        layout.addLayout(buttons)

    def save_product(self):

        name = self.name_input.text().strip()
        raw_price = self.price_input.text().strip()

        raw_price = raw_price.replace(",", "").replace("٬", "")
        raw_price = raw_price.translate(
            str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
        )
        raw_price = raw_price.translate(
            str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
        )

        if not name:
            QMessageBox.warning(
                self, "خطا", "نام محصول را وارد کنید."
            )
            return

        try:
            price = Decimal(raw_price)

            if price < 0:
                raise InvalidOperation

        except (InvalidOperation, ValueError):
            QMessageBox.warning(
                self, "خطا", "قیمت واردشده معتبر نیست."
            )
            return

        self.product_data = {
            "name": name,
            "price": price,
            "stock": self.stock_input.value()
        }

        self.accept()
