from pathlib import Path

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import (
    QDialog, QDoubleSpinBox, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSpinBox, QVBoxLayout
)

from view.assets import (
    DEFAULT_PRODUCT_IMAGE, load_icon, load_svg_pixmap, rounded_pixmap
)
from view.dialogs.image_picker import ImagePickerDialog


class ProductDialog(QDialog):
    def __init__(self, parent=None, product=None, taken_names=None):
        super().__init__(parent)
        self._product = product
        self._taken_names = {
            name.strip().casefold() for name in (taken_names or [])
        }
        self._image_path = None

        if product:
            image = product.get("image")
            if image and Path(image).exists() and Path(image).resolve() != DEFAULT_PRODUCT_IMAGE.resolve():
                self._image_path = str(image)

        self.setWindowTitle("ویرایش محصول" if product else "افزودن محصول")
        self.setModal(True)
        self.setFixedWidth(500)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 24, 26, 24)
        layout.setSpacing(16)

        layout.addLayout(self._build_header())
        layout.addLayout(self._build_image_section())
        layout.addLayout(self._build_form())

        self._error_label = QLabel("")
        self._error_label.setObjectName("ErrorLabel")
        self._error_label.setWordWrap(True)
        self._error_label.hide()
        layout.addWidget(self._error_label)

        layout.addLayout(self._build_buttons())

        if product:
            self.name_input.setText(product.get("name", ""))
            self.price_input.setValue(float(product.get("price", 0)))
            self.stock_input.setValue(int(product.get("stock", 0)))

        self._refresh_preview()
        self.name_input.textChanged.connect(self._error_label.hide)

    def _build_header(self):
        row = QHBoxLayout()
        row.setSpacing(14)

        if self._product:
            icon_name, start, end = "edit.svg", "#7B5BF0", "#A98BFF"
            title_text = "ویرایش محصول"
            subtitle_text = "اطلاعات محصول را ویرایش کنید."
        else:
            icon_name, start, end = "plus.svg", "#1FA98C", "#2BD3A5"
            title_text = "افزودن محصول"
            subtitle_text = "اطلاعات محصول جدید را وارد کنید."

        icon = QLabel()
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(48, 48)
        icon.setPixmap(load_svg_pixmap(icon_name, 22, 22, "#FFFFFF"))
        icon.setStyleSheet(
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
            f"stop:0 {start}, stop:1 {end}); border-radius: 15px;"
        )

        text_col = QVBoxLayout()
        text_col.setSpacing(2)
        title = QLabel(title_text)
        title.setObjectName("DialogTitle")
        subtitle = QLabel(subtitle_text)
        subtitle.setObjectName("DialogSubtitle")
        text_col.addWidget(title)
        text_col.addWidget(subtitle)

        row.addWidget(icon)
        row.addLayout(text_col, 1)
        return row

    def _build_image_section(self):
        row = QHBoxLayout()
        row.setSpacing(14)

        self.preview = QLabel()
        self.preview.setObjectName("PreviewImage")
        self.preview.setFixedSize(100, 100)
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)

        col = QVBoxLayout()
        col.setSpacing(6)
        label = QLabel("تصویر محصول")
        label.setObjectName("FieldLabel")
        hint = QLabel("اختیاری • JPG یا PNG")
        hint.setObjectName("Muted")

        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(8)
        choose = QPushButton("انتخاب تصویر")
        choose.setObjectName("SmallButton")
        choose.setCursor(Qt.CursorShape.PointingHandCursor)
        choose.setIcon(load_icon("image", "#C6CAE8", 16))
        choose.setIconSize(QSize(16, 16))
        choose.clicked.connect(self._choose_image)

        self.remove_image_button = QPushButton("حذف تصویر")
        self.remove_image_button.setObjectName("SmallButton")
        self.remove_image_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.remove_image_button.setIcon(load_icon("close", "#C6CAE8", 14))
        self.remove_image_button.setIconSize(QSize(14, 14))
        self.remove_image_button.clicked.connect(self._remove_image)

        buttons_row.addWidget(choose)
        buttons_row.addWidget(self.remove_image_button)
        buttons_row.addStretch(1)

        col.addWidget(label)
        col.addWidget(hint)
        col.addSpacing(2)
        col.addLayout(buttons_row)
        col.addStretch(1)

        row.addWidget(self.preview)
        row.addLayout(col, 1)
        return row

    def _build_form(self):
        col = QVBoxLayout()
        col.setSpacing(12)

        name_label = QLabel("نام محصول")
        name_label.setObjectName("FieldLabel")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("مثلاً: لپ‌تاپ ایسوس")
        self.name_input.setMinimumHeight(46)
        palette = self.name_input.palette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor("#6F769C"))
        self.name_input.setPalette(palette)
        col.addWidget(name_label)
        col.addWidget(self.name_input)

        row = QHBoxLayout()
        row.setSpacing(12)

        field_align = (
            Qt.AlignmentFlag.AlignRight
            | Qt.AlignmentFlag.AlignAbsolute
            | Qt.AlignmentFlag.AlignVCenter
        )

        price_col = QVBoxLayout()
        price_col.setSpacing(6)
        price_label = QLabel("قیمت (تومان)")
        price_label.setObjectName("FieldLabel")
        self.price_input = QDoubleSpinBox()
        self.price_input.setRange(0, 9_999_999_999)
        self.price_input.setDecimals(0)
        self.price_input.setGroupSeparatorShown(True)
        self.price_input.setSuffix(" تومان")
        self.price_input.setAlignment(field_align)
        self.price_input.setMinimumHeight(46)
        price_col.addWidget(price_label)
        price_col.addWidget(self.price_input)

        stock_col = QVBoxLayout()
        stock_col.setSpacing(6)
        stock_label = QLabel("موجودی (تعداد)")
        stock_label.setObjectName("FieldLabel")
        self.stock_input = QSpinBox()
        self.stock_input.setRange(0, 1_000_000)
        self.stock_input.setAlignment(field_align)
        self.stock_input.setMinimumHeight(46)
        stock_col.addWidget(stock_label)
        stock_col.addWidget(self.stock_input)

        row.addLayout(price_col, 3)
        row.addLayout(stock_col, 2)
        col.addLayout(row)
        return col

    def _build_buttons(self):
        row = QHBoxLayout()
        row.setSpacing(10)

        save = QPushButton("ذخیره محصول")
        save.setObjectName("PrimaryButton")
        save.setCursor(Qt.CursorShape.PointingHandCursor)
        save.setIcon(load_icon("check", "#FFFFFF", 17))
        save.setMinimumWidth(160)
        save.setDefault(True)
        save.clicked.connect(self.accept)

        cancel = QPushButton("انصراف")
        cancel.setObjectName("SecondaryButton")
        cancel.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel.setMinimumWidth(110)
        cancel.clicked.connect(self.reject)

        row.addWidget(save)
        row.addWidget(cancel)
        row.addStretch(1)
        return row

    def _refresh_preview(self):
        self.preview.setPixmap(rounded_pixmap(self._image_path, 80, 15))
        self.remove_image_button.setVisible(self._image_path is not None)

    def _choose_image(self):
        start_dir = str(Path(self._image_path).parent) if self._image_path else None
        file_path = ImagePickerDialog.pick(self, start_dir=start_dir)
        if not file_path:
            return
        self._image_path = file_path
        self._refresh_preview()

    def _remove_image(self):
        self._image_path = None
        self._refresh_preview()

    def _show_error(self, message):
        self._error_label.setText(message)
        self._error_label.show()

    def accept(self):
        name = self.name_input.text().strip()
        if not name:
            self._show_error("نام محصول را وارد کنید.")
            self.name_input.setFocus()
            return
        if name.casefold() in self._taken_names:
            self._show_error("محصولی با این نام قبلاً ثبت شده است.")
            self.name_input.setFocus()
            return
        self._error_label.hide()
        super().accept()

    def get_data(self):
        return {
            "name": self.name_input.text().strip(),
            "price": int(self.price_input.value()),
            "stock": self.stock_input.value(),
            "image": self._image_path,
        }
