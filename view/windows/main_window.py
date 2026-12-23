
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QFrame, QLabel,
    QPushButton, QStackedWidget
)
from PyQt6.QtCore import Qt

from view.api.api_client import APIClient
from view.pages.dashboard_page import DashboardPage
from view.pages.products_page import ProductsPage
from view.pages.placeholder_page import PlaceholderPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("سیستم مدیریت محصولات")
        self.resize(1440, 900)
        self.setMinimumSize(1100, 700)

        self.api = APIClient()
        self.buttons = {}

        self.build_ui()

    def build_ui(self):

        root = QWidget()
        root.setObjectName("Root")

        self.setCentralWidget(root)

        layout = QHBoxLayout(root)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(12)

        self.stack = QStackedWidget()

        self.dashboard = DashboardPage(self.api)
        self.products = ProductsPage(self.api)

        self.pages = {
            "dashboard": self.dashboard,
            "products": self.products,
            "categories": PlaceholderPage(
                "دسته‌بندی‌ها",
                "مدیریت دسته‌بندی محصولات"
            ),
            "users": PlaceholderPage(
                "کاربران",
                "مدیریت کاربران و نقش‌های دسترسی"
            ),
            "reports": PlaceholderPage(
                "گزارش‌ها",
                "گزارش‌های مدیریتی و آماری"
            ),
            "settings": PlaceholderPage(
                "تنظیمات",
                "تنظیمات برنامه"
            )
        }

        for page in self.pages.values():
            self.stack.addWidget(page)

        sidebar = self.create_sidebar()

        layout.addWidget(self.stack, 1)
        layout.addWidget(sidebar)

        self.set_page("dashboard")

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(235)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(15, 20, 15, 18)
        layout.setSpacing(10)

        brand = QLabel("◆ PRODUCT")
        brand.setStyleSheet(
            "font-size:20px; font-weight:900; color:#A78BFA;"
        )

        brand_sub = QLabel("MANAGEMENT SYSTEM")
        brand_sub.setObjectName("Muted")

        layout.addWidget(brand)
        layout.addWidget(brand_sub)
        layout.addSpacing(25)

        menu_title = QLabel("منوی اصلی")
        menu_title.setObjectName("Muted")

        layout.addWidget(menu_title)

        items = [
            ("dashboard", "◫   داشبورد"),
            ("products", "▦   محصولات"),
            ("categories", "◇   دسته‌بندی‌ها"),
            ("users", "♙   کاربران"),
            ("reports", "▤   گزارش‌ها")
        ]

        for key, title in items:

            button = QPushButton(title)
            button.setObjectName("NavButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)

            button.clicked.connect(
                lambda checked=False, k=key: self.set_page(k)
            )

            self.buttons[key] = button
            layout.addWidget(button)

        layout.addStretch()

        settings = QPushButton("⚙   تنظیمات")
        settings.setObjectName("NavButton")
        settings.clicked.connect(
            lambda: self.set_page("settings")
        )

        self.buttons["settings"] = settings

        layout.addWidget(settings)

        footer = QLabel(
            "سیستم مدیریت محصولات\nنسخه توسعه"
        )
        footer.setObjectName("Muted")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(footer)

        return sidebar

    def set_page(self, key):

        self.stack.setCurrentWidget(self.pages[key])

        for name, button in self.buttons.items():

            button.setProperty(
                "active",
                name == key
            )

            button.style().unpolish(button)
            button.style().polish(button)

        if key == "dashboard":
            self.dashboard.refresh()

        elif key == "products":
            self.products.load_products()
