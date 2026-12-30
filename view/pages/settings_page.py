from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget
)

from view.assets import load_svg_pixmap


def _chip(icon_name, text):
    chip = QFrame()
    chip.setObjectName("FeatureChip")
    layout = QHBoxLayout(chip)
    layout.setContentsMargins(12, 8, 12, 8)
    layout.setSpacing(8)
    icon = QLabel()
    icon.setPixmap(load_svg_pixmap(icon_name, 15, 15, "#B7A6FF"))
    icon.setFixedSize(15, 15)
    label = QLabel(text)
    label.setObjectName("ChipText")
    layout.addWidget(icon)
    layout.addWidget(label)
    return chip


def _guide_row(icon_name, gradient_start, gradient_end, title, text):
    row = QWidget()
    layout = QHBoxLayout(row)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(12)

    icon = QLabel()
    icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
    icon.setFixedSize(40, 40)
    icon.setPixmap(load_svg_pixmap(icon_name, 19, 19, "#FFFFFF"))
    icon.setStyleSheet(
        f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
        f"stop:0 {gradient_start}, stop:1 {gradient_end}); border-radius: 12px;"
    )

    text_layout = QVBoxLayout()
    text_layout.setSpacing(2)
    title_label = QLabel(title)
    title_label.setObjectName("GuideTitle")
    text_label = QLabel(text)
    text_label.setObjectName("GuideText")
    text_label.setWordWrap(True)
    text_layout.addWidget(title_label)
    text_layout.addWidget(text_label)

    layout.addWidget(icon, 0, Qt.AlignmentFlag.AlignTop)
    layout.addLayout(text_layout, 1)
    return row


class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        title = QLabel("تنظیمات")
        title.setObjectName("PageTitle")
        subtitle = QLabel("درباره برنامه و راهنمای استفاده")
        subtitle.setObjectName("SubTitle")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        about_panel = QFrame()
        about_panel.setObjectName("Panel")
        about_layout = QVBoxLayout(about_panel)
        about_layout.setContentsMargins(22, 20, 22, 20)
        about_layout.setSpacing(14)

        header_row = QHBoxLayout()
        header_row.setSpacing(14)
        logo = QLabel()
        logo.setPixmap(load_svg_pixmap("logo.svg", 58, 58, "#FFFFFF"))
        logo.setFixedSize(58, 58)

        name_col = QVBoxLayout()
        name_col.setSpacing(4)
        name_row = QHBoxLayout()
        name_row.setSpacing(10)
        app_name = QLabel("سیستم مدیریت محصولات")
        app_name.setStyleSheet("font-size: 19px; font-weight: 800; color: #FFFFFF;")
        version = QLabel("نسخه ۱.۰")
        version.setObjectName("VersionChip")
        name_row.addWidget(app_name)
        name_row.addWidget(version)
        name_row.addStretch(1)
        description = QLabel(
            "پنل مدیریت محصولات برای ثبت، ویرایش، جستجو و گزارش‌گیری از موجودی انبار طراحی شده است."
        )
        description.setObjectName("Muted")
        description.setWordWrap(True)
        name_col.addLayout(name_row)
        name_col.addWidget(description)

        header_row.addWidget(logo)
        header_row.addLayout(name_col, 1)
        about_layout.addLayout(header_row)

        chips_row = QHBoxLayout()
        chips_row.setSpacing(10)
        chips_row.addWidget(_chip("box.svg", "مدیریت محصولات"))
        chips_row.addWidget(_chip("search.svg", "جستجو و فیلتر"))
        chips_row.addWidget(_chip("chart.svg", "گزارش‌گیری"))
        chips_row.addWidget(_chip("image.svg", "تصویر محصول"))
        chips_row.addStretch(1)
        about_layout.addLayout(chips_row)

        layout.addWidget(about_panel)

        guide_panel = QFrame()
        guide_panel.setObjectName("Panel")
        guide_layout = QVBoxLayout(guide_panel)
        guide_layout.setContentsMargins(22, 20, 22, 20)
        guide_layout.setSpacing(16)

        guide_title = QLabel("راهنمای سریع")
        guide_title.setObjectName("PanelTitle")
        guide_layout.addWidget(guide_title)

        guide_layout.addWidget(_guide_row(
            "plus.svg", "#6D4AE6", "#8A67FF",
            "افزودن محصول",
            "روی دکمه «افزودن محصول» بزنید و نام، قیمت، موجودی و در صورت تمایل تصویر محصول را وارد کنید."
        ))
        guide_layout.addWidget(_guide_row(
            "edit.svg", "#7B5BF0", "#A98BFF",
            "ویرایش و حذف",
            "در ستون عملیات هر ردیف، با دکمه‌های ویرایش و حذف محصول را مدیریت کنید."
        ))
        guide_layout.addWidget(_guide_row(
            "search.svg", "#1E9E86", "#3BD9AE",
            "جستجو و فیلتر",
            "نام محصول را جستجو کنید یا با فیلتر، فقط محصولات موجود یا ناموجود را ببینید."
        ))
        guide_layout.addWidget(_guide_row(
            "chart.svg", "#D9406E", "#FF7A9C",
            "گزارش‌ها",
            "در صفحه گزارش‌ها، سهم ارزش موجودی هر محصول و محصولات نیازمند تأمین را ببینید."
        ))

        layout.addWidget(guide_panel)
        layout.addStretch(1)
