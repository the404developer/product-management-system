
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QGridLayout, QFrame
)

from view.components.metric_card import MetricCard
from view.api.api_client import APIError


def fa_number(value):
    return str(value).translate(
        str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
    )


class DashboardPage(QWidget):

    def __init__(self, api):
        super().__init__()

        self.api = api
        self.build_ui()
        self.refresh()

    def build_ui(self):

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 25, 30, 25)
        root.setSpacing(22)

        title = QLabel("داشبورد مدیریتی")
        title.setObjectName("PageTitle")

        subtitle = QLabel(
            "نمای کلی وضعیت محصولات و موجودی انبار"
        )
        subtitle.setObjectName("Muted")

        root.addWidget(title)
        root.addWidget(subtitle)

        cards = QGridLayout()
        cards.setSpacing(16)

        self.total_card = MetricCard(
            "تعداد محصولات", "—", "▦", "#A78BFA"
        )

        self.stock_card = MetricCard(
            "مجموع موجودی", "—", "◈", "#38BDF8"
        )

        self.low_card = MetricCard(
            "موجودی محدود", "—", "!", "#FBBF24"
        )

        self.value_card = MetricCard(
            "ارزش تقریبی انبار", "—", "◉", "#34D399"
        )

        cards.addWidget(self.total_card, 0, 0)
        cards.addWidget(self.stock_card, 0, 1)
        cards.addWidget(self.low_card, 1, 0)
        cards.addWidget(self.value_card, 1, 1)

        root.addLayout(cards)

        panel = QFrame()
        panel.setObjectName("Panel")

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(22, 22, 22, 22)

        section = QLabel("خلاصه وضعیت انبار")
        section.setObjectName("SectionTitle")

        self.summary = QLabel(
            "اطلاعات پس از اتصال به سرور نمایش داده می‌شود."
        )
        self.summary.setObjectName("Muted")
        self.summary.setWordWrap(True)

        panel_layout.addWidget(section)
        panel_layout.addWidget(self.summary)

        root.addWidget(panel)
        root.addStretch()

    def refresh(self):

        try:
            products = self.api.get_products()

        except APIError:
            self.summary.setText(
                "اتصال به سرور برقرار نیست. "
                "پس از اجرای FastAPI دوباره صفحه را باز کنید."
            )
            return

        total = len(products)

        stock = sum(
            int(product.get("stock", 0))
            for product in products
        )

        low = sum(
            1 for product in products
            if int(product.get("stock", 0)) <= 5
        )

        value = sum(
            float(product.get("price", 0))
            * int(product.get("stock", 0))
            for product in products
        )

        self.total_card.set_value(fa_number(total))
        self.stock_card.set_value(fa_number(f"{stock:,}"))
        self.low_card.set_value(fa_number(low))
        self.value_card.set_value(
            fa_number(f"{value:,.0f}") + " تومان"
        )

        self.summary.setText(
            f"در حال حاضر {fa_number(total)} محصول ثبت شده است. "
            f"مجموع موجودی انبار {fa_number(stock)} واحد است."
        )
