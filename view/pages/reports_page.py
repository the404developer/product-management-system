from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget
)

from view.assets import load_svg_pixmap, rounded_pixmap
from view.components.status_badge import StatusBadge
from view.formatting import fa_digits, fa_number, fa_price


def _clear_layout(layout):
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget is not None:
            widget.deleteLater()
        elif item.layout() is not None:
            _clear_layout(item.layout())


class _StatCard(QFrame):
    def __init__(self, title, icon_name, gradient_start, gradient_end):
        super().__init__()
        self.setObjectName("ReportCard")
        self.setMinimumHeight(86)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(12)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        label_align = (
            Qt.AlignmentFlag.AlignRight
            | Qt.AlignmentFlag.AlignAbsolute
            | Qt.AlignmentFlag.AlignVCenter
        )
        title_label = QLabel(title)
        title_label.setObjectName("ReportTitle")
        title_label.setAlignment(label_align)
        self.value_label = QLabel("۰")
        self.value_label.setObjectName("ReportValue")
        self.value_label.setAlignment(label_align)
        text_layout.addWidget(title_label)
        text_layout.addWidget(self.value_label)
        text_layout.addStretch()

        icon = QLabel()
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(42, 42)
        icon.setPixmap(load_svg_pixmap(icon_name, 21, 21, "#FFFFFF"))
        icon.setStyleSheet(
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
            f"stop:0 {gradient_start}, stop:1 {gradient_end}); border-radius: 13px;"
        )

        layout.addLayout(text_layout, 1)
        layout.addWidget(icon, 0, Qt.AlignmentFlag.AlignVCenter)

    def set_value(self, value):
        self.value_label.setText(str(value))


class ReportsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        title = QLabel("گزارش‌ها")
        title.setObjectName("PageTitle")
        subtitle = QLabel("تحلیل وضعیت انبار و ارزش موجودی محصولات")
        subtitle.setObjectName("SubTitle")
        layout.addWidget(title)
        layout.addWidget(subtitle)

        stats_row = QHBoxLayout()
        stats_row.setSpacing(14)
        self.total_stat = _StatCard("کل محصولات", "layers.svg", "#1FA98C", "#2BD3A5")
        self.available_stat = _StatCard("محصولات موجود", "check.svg", "#1E9E86", "#3BD9AE")
        self.low_stat = _StatCard("نیازمند تأمین", "alert.svg", "#E0456E", "#FF7A9C")
        self.stock_stat = _StatCard("مجموع موجودی انبار", "box.svg", "#7B5BF0", "#A98BFF")
        for card in (self.total_stat, self.available_stat, self.low_stat, self.stock_stat):
            stats_row.addWidget(card, 1)
        layout.addLayout(stats_row)

        panels_row = QHBoxLayout()
        panels_row.setSpacing(16)

        share_panel = QFrame()
        share_panel.setObjectName("Panel")
        share_layout = QVBoxLayout(share_panel)
        share_layout.setContentsMargins(20, 18, 20, 18)
        share_layout.setSpacing(4)
        share_title = QLabel("سهم ارزش موجودی محصولات")
        share_title.setObjectName("PanelTitle")
        self.share_subtitle = QLabel("")
        self.share_subtitle.setObjectName("PanelSub")
        share_layout.addWidget(share_title)
        share_layout.addWidget(self.share_subtitle)
        share_layout.addSpacing(10)

        self.share_container = QWidget()
        self.share_list = QVBoxLayout(self.share_container)
        self.share_list.setContentsMargins(0, 0, 0, 0)
        self.share_list.setSpacing(14)
        share_layout.addWidget(self.share_container)
        share_layout.addStretch(1)

        priority_panel = QFrame()
        priority_panel.setObjectName("Panel")
        priority_layout = QVBoxLayout(priority_panel)
        priority_layout.setContentsMargins(20, 18, 20, 18)
        priority_layout.setSpacing(4)
        priority_title = QLabel("اولویت تأمین")
        priority_title.setObjectName("PanelTitle")
        self.priority_subtitle = QLabel("")
        self.priority_subtitle.setObjectName("PanelSub")
        priority_layout.addWidget(priority_title)
        priority_layout.addWidget(self.priority_subtitle)
        priority_layout.addSpacing(10)

        self.priority_container = QWidget()
        self.priority_list = QVBoxLayout(self.priority_container)
        self.priority_list.setContentsMargins(0, 0, 0, 0)
        self.priority_list.setSpacing(10)
        priority_layout.addWidget(self.priority_container)
        priority_layout.addStretch(1)

        panels_row.addWidget(share_panel, 3)
        panels_row.addWidget(priority_panel, 2)
        layout.addLayout(panels_row, 1)

    def update_products(self, products):
        total = len(products)
        available = sum(1 for p in products if int(p.get("stock", 0)) > 0)
        out_of_stock = total - available
        total_stock = sum(int(p.get("stock", 0)) for p in products)
        total_value = sum(
            int(p.get("price", 0)) * int(p.get("stock", 0))
            for p in products
        )

        self.total_stat.set_value(fa_number(total))
        self.available_stat.set_value(fa_number(available))
        self.low_stat.set_value(fa_number(out_of_stock))
        self.stock_stat.set_value(fa_number(total_stock))
        self.share_subtitle.setText(f"ارزش کل موجودی: {fa_price(total_value)}")

        self._rebuild_share_list(products, total_value)
        self._rebuild_priority_list(products)

    def _rebuild_share_list(self, products, total_value):
        _clear_layout(self.share_list)

        valued = [
            (
                p,
                int(p.get("price", 0)) * int(p.get("stock", 0)),
            )
            for p in products
        ]
        valued.sort(key=lambda item: item[1], reverse=True)

        if not valued:
            empty = QLabel("هنوز محصولی ثبت نشده است.")
            empty.setObjectName("Muted")
            self.share_list.addWidget(empty)
            return

        max_value = max((value for _, value in valued), default=0)

        for rank, (product, value) in enumerate(valued, start=1):
            row = QWidget()
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(10)

            rank_label = QLabel(fa_digits(rank))
            rank_label.setObjectName("RankBadge")
            rank_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            rank_label.setFixedSize(26, 26)

            thumb = QLabel()
            thumb.setFixedSize(34, 34)
            thumb.setPixmap(rounded_pixmap(product.get("image"), 34, 9))

            text_layout = QVBoxLayout()
            text_layout.setSpacing(6)

            top_row = QHBoxLayout()
            top_row.setSpacing(8)
            name = QLabel(product.get("name", ""))
            name.setObjectName("ProductName")
            if value <= 0:
                caption_text = "بدون موجودی"
            else:
                share = round(value * 100 / total_value) if total_value else 0
                caption_text = f"{fa_digits(share)}٪ • {fa_number(value)} تومان"
            caption = QLabel(caption_text)
            caption.setObjectName("FooterText")
            top_row.addWidget(name)
            top_row.addStretch(1)
            top_row.addWidget(caption)

            bar = QProgressBar()
            bar.setObjectName("ShareBar")
            bar.setRange(0, 100)
            bar.setTextVisible(False)
            bar.setFixedHeight(8)
            bar.setValue(int(value * 100 / max_value) if max_value else 0)

            text_layout.addLayout(top_row)
            text_layout.addWidget(bar)

            row_layout.addWidget(rank_label)
            row_layout.addWidget(thumb)
            row_layout.addLayout(text_layout, 1)
            self.share_list.addWidget(row)

    def _rebuild_priority_list(self, products):
        _clear_layout(self.priority_list)

        priority = sorted(
            (p for p in products if int(p.get("stock", 0)) <= 5),
            key=lambda p: (int(p.get("stock", 0)), p.get("name", ""))
        )

        if not priority:
            self.priority_subtitle.setText("وضعیت انبار مطلوب است")
            box = QFrame()
            box.setObjectName("Panel")
            box_layout = QVBoxLayout(box)
            box_layout.setContentsMargins(16, 18, 16, 18)
            box_layout.setSpacing(6)
            box_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            check = QLabel()
            check.setAlignment(Qt.AlignmentFlag.AlignCenter)
            check.setPixmap(load_svg_pixmap("check.svg", 30, 30, "#4BE0B4"))
            title = QLabel("همه محصولات موجود هستند")
            title.setObjectName("PanelTitle")
            title.setAlignment(Qt.AlignmentFlag.AlignCenter)
            sub = QLabel("موجودی همه محصولات بیشتر از ۵ عدد است.")
            sub.setObjectName("PanelSub")
            sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box_layout.addWidget(check)
            box_layout.addWidget(title)
            box_layout.addWidget(sub)
            self.priority_list.addWidget(box)
            return

        self.priority_subtitle.setText(
            f"{fa_digits(len(priority))} محصول نیاز به تأمین دارند"
        )

        for product in priority:
            row = QWidget()
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(10)

            thumb = QLabel()
            thumb.setFixedSize(34, 34)
            thumb.setPixmap(rounded_pixmap(product.get("image"), 34, 9))

            name = QLabel(product.get("name", ""))
            name.setObjectName("ProductName")

            badge = StatusBadge(product.get("stock", 0))

            row_layout.addWidget(thumb)
            row_layout.addWidget(name)
            row_layout.addStretch(1)
            row_layout.addWidget(badge)
            self.priority_list.addWidget(row)
