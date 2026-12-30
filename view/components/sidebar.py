from PyQt6.QtCore import QSize, Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
)

from view.assets import load_icon, load_svg_pixmap
from view.formatting import fa_digits


class NavButton(QPushButton):
    def __init__(self, title, icon_name, show_badge=False):
        super().__init__()
        self.setObjectName("NavButton")
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setFixedHeight(52)
        self._icon_name = icon_name

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 0, 16, 0)
        layout.setSpacing(12)

        self.icon_label = QLabel()
        self.icon_label.setFixedSize(22, 22)
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        self.text_label = QLabel(title)
        self.text_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        self.badge = QLabel("۰")
        self.badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.badge.setFixedHeight(22)
        self.badge.setMinimumWidth(28)
        self.badge.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.badge.setVisible(show_badge)
        self._show_badge = show_badge

        layout.addWidget(self.icon_label)
        layout.addWidget(self.text_label)
        layout.addWidget(self.badge, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addStretch(1)

        self.set_active(False)

    def set_active(self, active):
        self.setProperty("active", active)
        self.style().unpolish(self)
        self.style().polish(self)
        color = "#FFFFFF" if active else "#A3A9CE"
        weight = 800 if active else 600
        self.text_label.setStyleSheet(
            f"background: transparent; color: {color}; font-size: 14px; font-weight: {weight};"
        )
        self.icon_label.setPixmap(load_svg_pixmap(self._icon_name, 21, 21, color))
        badge_bg = "rgba(255, 255, 255, 0.22)" if active else "#1F2550"
        badge_color = "#FFFFFF" if active else "#B7BCDD"
        self.badge.setStyleSheet(
            f"background: {badge_bg}; color: {badge_color}; border-radius: 10px; "
            f"padding: 2px 8px; font-size: 11px; font-weight: 700;"
        )

    def set_badge(self, text):
        self.badge.setText(text)


class Sidebar(QFrame):
    page_requested = pyqtSignal(int)
    logout_requested = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setObjectName("Sidebar")
        self.setFixedWidth(280)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.buttons = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 26, 22, 22)
        layout.setSpacing(6)

        brand_row = QHBoxLayout()
        brand_row.setSpacing(12)
        logo = QLabel()
        logo.setPixmap(load_svg_pixmap("logo.svg", 48, 48, "#FFFFFF"))
        logo.setFixedSize(48, 48)

        brand_text = QVBoxLayout()
        brand_text.setSpacing(2)
        name = QLabel("مدیریت محصولات")
        name.setObjectName("BrandName")
        version = QLabel("پنل مدیریت • نسخه ۱.۰")
        version.setObjectName("BrandVersion")
        brand_text.addWidget(name)
        brand_text.addWidget(version)

        brand_row.addWidget(logo)
        brand_row.addLayout(brand_text, 1)
        layout.addLayout(brand_row)
        layout.addSpacing(26)

        section = QLabel("منوی اصلی")
        section.setObjectName("SectionLabel")
        layout.addWidget(section)
        layout.addSpacing(6)

        items = [
            ("داشبورد", "dashboard.svg", 0),
            ("مدیریت محصولات", "box.svg", 1),
            ("گزارش‌ها", "chart.svg", 2),
        ]
        for title, icon_name, index in items:
            button = NavButton(title, icon_name, show_badge=(index == 1))
            button.clicked.connect(lambda checked=False, i=index: self.page_requested.emit(i))
            self.buttons.append(button)
            layout.addWidget(button)

        layout.addSpacing(14)
        separator = QFrame()
        separator.setObjectName("SidebarSeparator")
        separator.setFixedHeight(1)
        layout.addWidget(separator)
        layout.addSpacing(10)

        settings = NavButton("تنظیمات", "settings.svg")
        settings.clicked.connect(lambda: self.page_requested.emit(3))
        self.buttons.append(settings)
        layout.addWidget(settings)
        layout.addStretch(1)

        profile = QFrame()
        profile.setObjectName("ProfileCard")
        profile_layout = QVBoxLayout(profile)
        profile_layout.setContentsMargins(14, 14, 14, 14)
        profile_layout.setSpacing(12)

        user_row = QHBoxLayout()
        user_row.setSpacing(10)
        avatar = QLabel()
        avatar.setObjectName("Avatar")
        avatar.setFixedSize(42, 42)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setPixmap(load_svg_pixmap("user.svg", 20, 20, "#FFFFFF"))
        user_text = QVBoxLayout()
        user_text.setSpacing(1)
        profile_name = QLabel("مدیر سیستم")
        profile_name.setObjectName("ProfileName")
        profile_role = QLabel("خوش آمدید")
        profile_role.setObjectName("ProfileRole")
        user_text.addWidget(profile_name)
        user_text.addWidget(profile_role)
        user_row.addWidget(avatar)
        user_row.addLayout(user_text, 1)
        profile_layout.addLayout(user_row)

        logout = QPushButton("خروج از حساب")
        logout.setObjectName("LogoutButton")
        logout.setCursor(Qt.CursorShape.PointingHandCursor)
        logout.setIcon(load_icon("logout", "#B9BEDF", 17))
        logout.setIconSize(QSize(17, 17))
        logout.clicked.connect(self.logout_requested.emit)
        profile_layout.addWidget(logout)

        layout.addWidget(profile)

    def set_active(self, active_index):
        for index, button in enumerate(self.buttons):
            button.set_active(index == active_index)

    def set_product_count(self, count):
        self.buttons[1].set_badge(fa_digits(count))
