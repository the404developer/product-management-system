from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QDialog, QMainWindow, QMessageBox, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget
)

from view.assets import asset_path
from view.components.sidebar import Sidebar
from view.dialogs.confirm_dialog import ConfirmDialog
from view.dialogs.product_dialog import ProductDialog
from view.pages.dashboard_page import DashboardPage
from view.pages.products_page import ProductsPage
from view.pages.reports_page import ReportsPage
from view.pages.settings_page import SettingsPage
from view.api.api_client import APIClient, APIError


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("مدیریت محصولات")
        self.resize(1640, 930)
        self.setMinimumSize(1280, 760)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self.api = APIClient()
        self.products = self._load_products()
        self._search_text = ""
        self._statuses = ["available", "unavailable"]

        self._build_ui()
        self._connect_signals()
        self._refresh_pages()
        self.sidebar.set_active(0)

    def _build_ui(self):
        root = QWidget()
        root.setObjectName("AppRoot")
        root.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.setCentralWidget(root)

        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        self.sidebar = Sidebar()
        root_layout.addWidget(self.sidebar)

        content = QWidget()
        content.setObjectName("MainContent")
        content.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 24, 28, 24)
        content_layout.setSpacing(0)

        self.pages = QStackedWidget()

        self.dashboard_page = DashboardPage()
        self.products_page = ProductsPage()
        self.reports_page = ReportsPage()
        self.settings_page = SettingsPage()

        for page in (
                self.dashboard_page,
                self.products_page,
                self.reports_page,
                self.settings_page,
        ):
            self.pages.addWidget(page)

        content_layout.addWidget(self.pages, 1)
        root_layout.addWidget(content, 1)

    def _filter_pages(self):
        return self.dashboard_page, self.products_page

    def _connect_signals(self):
        self.sidebar.page_requested.connect(self.change_page)
        self.sidebar.logout_requested.connect(self.logout)

        for page in self._filter_pages():
            page.add_requested.connect(self.add_product)
            page.edit_requested.connect(self.edit_product)
            page.delete_requested.connect(self.delete_product)
            page.search_changed.connect(
                lambda text, p=page: self._on_search_changed(text, p)
            )
            page.filter_changed.connect(
                lambda statuses, p=page: self._on_filter_changed(statuses, p)
            )

    def change_page(self, index):
        self.pages.setCurrentIndex(index)
        self.sidebar.set_active(index)

    def _on_search_changed(self, text, source):
        self._search_text = text
        for page in self._filter_pages():
            if page is not source:
                page.toolbar.set_search_text(text)
        self._apply_filters()

    def _on_filter_changed(self, statuses, source):
        self._statuses = list(statuses)
        for page in self._filter_pages():
            if page is not source:
                page.toolbar.set_selection(self._statuses)
        self._apply_filters()

    def _reset_filters(self):
        self._search_text = ""
        self._statuses = ["available", "unavailable"]
        for page in self._filter_pages():
            page.toolbar.reset()
        self._apply_filters()

    def _apply_filters(self):
        text = self._search_text.strip().casefold()
        statuses = set(self._statuses)

        visible = []
        for product in self.products:
            if text and text not in str(product.get("name", "")).casefold():
                continue
            stock = int(product.get("stock", 0))
            if statuses == {"available"} and stock <= 0:
                continue
            if statuses == {"unavailable"} and stock > 0:
                continue
            visible.append(product)

        self._refresh_pages(visible)

    def _refresh_pages(self, visible=None):
        visible = self.products if visible is None else visible

        self.dashboard_page.update_products(self.products, visible)
        self.products_page.update_products(self.products, visible)
        self.reports_page.update_products(self.products)
        self.sidebar.set_product_count(len(self.products))

    def _load_products(self):
        try:
            rows = self.api.get_products()
        except APIError as error:
            QMessageBox.warning(self, "خطای اتصال", str(error))
            return []

        products = []
        for row in rows:
            products.append({
                "id": row["id"],
                "name": row["name"],
                "price": int(row.get("price", 0)),
                "stock": int(row.get("stock", 0)),
                "image": row.get("image"),
            })
        return products

    def add_product(self):
        taken_names = [p["name"] for p in self.products]
        dialog = ProductDialog(self, taken_names=taken_names)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()
        try:
            created = self.api.create_product(
                data["name"], data["image"], data["price"], data["stock"]
            )
        except APIError as error:
            QMessageBox.warning(self, "ثبت محصول ناموفق بود", str(error))
            return

        self.products.append({
            "id": created["id"],
            "name": created["name"],
            "price": int(created.get("price", data["price"])),
            "stock": int(created.get("stock", data["stock"])),
            "image": data["image"],
        })
        self._reset_filters()

    def edit_product(self, product):
        taken_names = [
            p["name"] for p in self.products if p is not product
        ]

        dialog = ProductDialog(
            self,
            product=product,
            taken_names=taken_names
        )

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        data = dialog.get_data()

        try:
            updated = self.api.update_product(product["id"], data)

        except APIError as error:
            QMessageBox.warning(
                self,
                "ویرایش محصول ناموفق بود",
                str(error)
            )
            return

        product.update({
            "name": updated["name"],
            "price": int(updated["price"]),
            "stock": int(updated["stock"]),
            "image": updated.get("image")
        })

        self._apply_filters()

    def delete_product(self, product):
        confirmed = ConfirmDialog.ask(
            self,
            "حذف محصول",
            f'آیا از حذف «{product["name"]}» مطمئن هستید؟',
            confirm_text="حذف"
        )

        if not confirmed:
            return

        try:
            self.api.delete_product(product["id"])

        except APIError as error:
            QMessageBox.warning(
                self,
                "حذف محصول ناموفق بود",
                str(error)
            )
            return

        self.products.remove(product)
        self._apply_filters()

    def logout(self):
        confirmed = ConfirmDialog.ask(
            self,
            "خروج از حساب",
            "آیا می‌خواهید از حساب کاربری خارج شوید؟",
            confirm_text="خروج",
            icon_name="logout.svg",
            icon_color="#C6CAE8",
            danger=False
        )
        if confirmed:
            self.close()
