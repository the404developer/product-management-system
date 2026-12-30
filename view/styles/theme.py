from PyQt6.QtGui import QFontDatabase

from view.assets import FONTS_DIR, asset_path

PREFERRED_FONTS = (
    "Vazirmatn",
    "Vazir",
    "IRANSansX",
    "IRANSans",
    "Segoe UI",
    "Tahoma",
    "DejaVu Sans",
    "Arial",
)

_fonts_loaded = False


def _load_bundled_fonts():
    global _fonts_loaded
    if _fonts_loaded:
        return
    _fonts_loaded = True
    if FONTS_DIR.is_dir():
        for font_file in sorted(FONTS_DIR.glob("*.ttf")):
            QFontDatabase.addApplicationFont(str(font_file))


def pick_font_family():
    _load_bundled_fonts()
    available = set(QFontDatabase.families())
    for family in PREFERRED_FONTS:
        if family in available:
            return family
    return QFontDatabase.systemFont(QFontDatabase.SystemFont.GeneralFont).family()


def get_stylesheet(font_family=None):
    font_family = font_family or pick_font_family()
    spin_up = asset_path("icons", "chevron-up.svg")
    spin_down = asset_path("icons", "chevron-down.svg")

    return f"""
    * {{
        font-family: "{font_family}";
        font-size: 14px;
        color: #F4F3FF;
    }}
    QMainWindow, QWidget#AppRoot, QWidget#MainContent, QStackedWidget {{
        background: #0B0E21;
    }}

    /* ---------- Sidebar ---------- */
    QFrame#Sidebar {{
        background: #0E1229;
        border-left: 1px solid #1C2246;
    }}
    QLabel#BrandName {{
        font-size: 19px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#BrandVersion {{
        font-size: 11px;
        color: #8E94BA;
    }}
    QLabel#SectionLabel {{
        font-size: 11px;
        font-weight: 700;
        color: #6F769C;
    }}
    QFrame#SidebarSeparator {{
        background: #1E2447;
    }}
    QPushButton#NavButton {{
        background: transparent;
        border: none;
        border-radius: 14px;
        padding: 0;
        text-align: right;
    }}
    QPushButton#NavButton:hover {{
        background: #171D3D;
    }}
    QPushButton#NavButton[active="true"] {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7C5CFF, stop:1 #5A36D6);
    }}
    QFrame#ProfileCard {{
        background: #141936;
        border: 1px solid #232A52;
        border-radius: 18px;
    }}
    QLabel#Avatar {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #9B7BFF, stop:1 #5B34D6);
        border-radius: 21px;
    }}
    QLabel#ProfileName {{
        font-size: 14px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QLabel#ProfileRole {{
        font-size: 12px;
        color: #8E94BA;
    }}
    QPushButton#LogoutButton {{
        background: #1A2044;
        color: #C6CAE8;
        border: none;
        border-radius: 11px;
        padding: 0 12px;
        min-height: 38px;
        font-size: 13px;
        font-weight: 600;
        text-align: right;
    }}
    QPushButton#LogoutButton:hover {{
        background: #3A1E38;
        color: #FF9DB3;
    }}

    /* ---------- Headings ---------- */
    QLabel#GreetingTitle {{
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#PageTitle {{
        font-size: 24px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#SubTitle {{
        font-size: 14px;
        color: #9298BD;
    }}
    QLabel#Muted {{
        font-size: 13px;
        color: #9298BD;
    }}

    /* ---------- Metric cards ---------- */
    QFrame#MetricCard {{
        background: #141935;
        border: 1px solid #232A52;
        border-radius: 20px;
    }}
    QFrame#MetricCard[kind="total"] {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #12393A, stop:1 #141935);
        border: 1px solid #1E4A4A;
    }}
    QFrame#MetricCard[kind="value"] {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #241E55, stop:1 #141935);
        border: 1px solid #332B66;
    }}
    QFrame#MetricCard[kind="empty"] {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #3A1A33, stop:1 #141935);
        border: 1px solid #4A2440;
    }}
    QLabel#MetricTitle {{
        font-size: 13px;
        font-weight: 600;
        color: #B7BCDD;
    }}
    QLabel#MetricValue {{
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#MetricValue[compact="true"] {{
        font-size: 22px;
    }}
    QLabel#MetricSub {{
        font-size: 12px;
        color: #8F95BC;
    }}
    QLabel#MetricIcon {{
        border-radius: 18px;
    }}

    /* ---------- Inputs & toolbar ---------- */
    QLineEdit, QSpinBox, QDoubleSpinBox {{
        background-color: #121733;
        color: #F4F3FF;
        border: 1.5px solid #262D58;
        border-radius: 12px;
        padding: 0 40px 0 12px;
        min-height: 46px;
        font-size: 14px;
        selection-background-color: #7C5CFF;
        selection-color: #FFFFFF;
    }}
    QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
        border: 1.5px solid #7C5CFF;
        background-color: #151B3B;
    }}
    QLineEdit#SearchInput {{
        border-radius: 15px;
        padding: 0 12px;
        min-height: 50px;
        font-size: 14px;
    }}
    QLineEdit#SearchInput:focus {{
        border: 1.5px solid #7C5CFF;
    }}
    QFrame#SearchBox {{
        background-color: #121733;
        border: 1.5px solid #262D58;
        border-radius: 15px;
        min-height: 50px;
        max-height: 50px;
    }}
    QFrame#SearchBox[focused="true"] {{
        border: 1.5px solid #7C5CFF;
        background-color: #151B3B;
    }}
    QLineEdit#SearchField {{
        background: transparent;
        border: none;
        border-radius: 0;
        padding: 0;
        min-height: 0;
        font-size: 14px;
        selection-background-color: #7C5CFF;
        selection-color: #FFFFFF;
    }}
    QLabel#SearchIcon {{
        background: transparent;
    }}
    QSpinBox::up-button, QDoubleSpinBox::up-button {{
        subcontrol-origin: border;
        subcontrol-position: top left;
        width: 28px;
        margin: 3px 3px 0 3px;
        border: none;
        border-radius: 8px;
        background: #1B2146;
    }}
    QSpinBox::down-button, QDoubleSpinBox::down-button {{
        subcontrol-origin: border;
        subcontrol-position: bottom left;
        width: 28px;
        margin: 0 3px 3px 3px;
        border: none;
        border-radius: 8px;
        background: #1B2146;
    }}
    QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover,
    QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {{
        background: #2A3160;
    }}
    QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {{
        image: url("{spin_up}");
        width: 11px;
        height: 11px;
    }}
    QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {{
        image: url("{spin_down}");
        width: 11px;
        height: 11px;
    }}

    QPushButton {{
        background: #20264A;
        color: #E4E6F7;
        border: none;
        border-radius: 13px;
        padding: 0 18px;
        font-size: 14px;
        font-weight: 600;
    }}
    QPushButton:hover {{
        background: #2A3160;
    }}
    QPushButton#PrimaryButton {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6D4AE6, stop:1 #8A67FF);
        color: #FFFFFF;
        border: none;
        border-radius: 15px;
        padding: 0 22px;
        min-height: 50px;
        font-size: 14px;
        font-weight: 700;
    }}
    QPushButton#PrimaryButton:hover {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7C5BF0, stop:1 #9B80FF);
    }}
    QPushButton#PrimaryButton:pressed {{
        background: #5A3ACB;
    }}
    QPushButton#SecondaryButton {{
        background: #1A2044;
        border: 1px solid #2A315C;
        color: #D5D8F0;
        border-radius: 13px;
        padding: 0 18px;
        min-height: 50px;
    }}
    QPushButton#SecondaryButton:hover {{
        background: #232A55;
        border-color: #3D457E;
    }}
    QPushButton#SmallButton {{
        background: #1A2044;
        border: 1px solid #2A315C;
        color: #D5D8F0;
        border-radius: 11px;
        padding: 0 14px;
        min-height: 38px;
        font-size: 13px;
        font-weight: 600;
    }}
    QPushButton#SmallButton:hover {{
        background: #232A55;
        border-color: #3D457E;
    }}
    QPushButton#DangerButton {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #D93A66, stop:1 #F05B84);
        color: #FFFFFF;
        border: none;
        border-radius: 13px;
        padding: 0 18px;
        min-height: 50px;
        font-weight: 700;
    }}
    QPushButton#DangerButton:hover {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #E54976, stop:1 #FF7197);
    }}
    QPushButton#FilterButton {{
        background: #121733;
        border: 1.5px solid #262D58;
        border-radius: 15px;
        padding: 0 16px;
        min-height: 48px;
        font-size: 14px;
        font-weight: 600;
        color: #D5D8F0;
        text-align: right;
    }}
    QPushButton#FilterButton:hover {{
        border: 1.5px solid #3D457E;
        background: #171D40;
    }}
    QPushButton#FilterButton:pressed {{
        border: 1.5px solid #7C5CFF;
    }}

    /* ---------- Table ---------- */
    QTableWidget#ProductTable {{
        background: #111630;
        alternate-background-color: #131935;
        border: 1px solid #232A52;
        border-radius: 18px;
        gridline-color: transparent;
        outline: 0;
        selection-background-color: transparent;
        selection-color: #F4F3FF;
    }}
    QTableWidget#ProductTable::item {{
        padding: 4px 8px;
        border-bottom: 1px solid #1D2346;
    }}
    QTableWidget#ProductTable::item:selected {{
        background: transparent;
    }}
    QHeaderView {{
        background: transparent;
        border: none;
    }}
    QHeaderView::section {{
        background-color: #1A2044;
        color: #A9AFD4;
        padding: 0 10px;
        font-size: 12px;
        font-weight: 700;
        border: none;
        border-bottom: 1px solid #262C55;
    }}
    QHeaderView::section:first {{
        border-top-right-radius: 17px;
    }}
    QHeaderView::section:last {{
        border-top-left-radius: 17px;
    }}
    QTableCornerButton::section {{
        background: #1A2044;
        border: none;
    }}
    QWidget#CellWidget {{
        background: transparent;
    }}
    QLabel#ProductName {{
        font-size: 14px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QLabel#ProductCode {{
        font-size: 11px;
        color: #7E84A8;
    }}
    QLabel#RowNumber {{
        font-size: 13px;
        font-weight: 600;
        color: #8E94BA;
    }}
    QLabel#PriceText {{
        font-size: 14px;
        font-weight: 700;
        color: #E9EBFA;
    }}
    QPushButton#EditButton {{
        background: #2A2358;
        border: 1px solid #4B3A9E;
        border-radius: 10px;
        padding: 0;
    }}
    QPushButton#EditButton:hover {{
        background: #3A2F7A;
        border-color: #8B6BFF;
    }}
    QPushButton#EditButton:pressed {{
        background: #4A3B9A;
    }}
    QPushButton#DeleteButton {{
        background: #3A1D30;
        border: 1px solid #6E2A4C;
        border-radius: 10px;
        padding: 0;
    }}
    QPushButton#DeleteButton:hover {{
        background: #55243F;
        border-color: #F0668C;
    }}
    QPushButton#DeleteButton:pressed {{
        background: #6A2A4B;
    }}
    QLabel#StockBadge {{
        border-radius: 11px;
        padding: 4px 10px;
        font-size: 12px;
        font-weight: 700;
    }}
    QLabel#StockBadge[state="in"] {{
        background: #123B34;
        color: #4BE0B4;
    }}
    QLabel#StockBadge[state="low"] {{
        background: #3D3115;
        color: #F7C25B;
    }}
    QLabel#StockBadge[state="out"] {{
        background: #3D1A2A;
        color: #FF8FA8;
    }}
    QLabel#EmptyTitle {{
        font-size: 16px;
        font-weight: 700;
        color: #D9DCF2;
    }}
    QLabel#EmptySub {{
        font-size: 13px;
        color: #8E94BA;
    }}

    /* ---------- Footer & panels ---------- */
    QFrame#FooterBar {{
        background: #141936;
        border: 1px solid #222950;
        border-radius: 14px;
    }}
    QLabel#FooterText {{
        font-size: 13px;
        font-weight: 500;
        color: #A9AFD4;
    }}
    QLabel#FooterStrong {{
        font-size: 13px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QFrame#Panel {{
        background: #121733;
        border: 1px solid #232A52;
        border-radius: 18px;
    }}
    QLabel#PanelTitle {{
        font-size: 15px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QLabel#PanelSub {{
        font-size: 12px;
        color: #8E94BA;
    }}
    QFrame#ReportCard {{
        background: #141935;
        border: 1px solid #232A52;
        border-radius: 16px;
    }}
    QLabel#ReportValue {{
        font-size: 22px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#ReportTitle {{
        font-size: 12px;
        font-weight: 600;
        color: #A9AFD4;
    }}
    QProgressBar#ShareBar {{
        background: #1B2145;
        border: none;
        border-radius: 4px;
        min-height: 8px;
        max-height: 8px;
    }}
    QProgressBar#ShareBar::chunk {{
        border-radius: 4px;
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #6D4AE6, stop:1 #9B7BFF);
    }}
    QLabel#RankBadge {{
        background: #1B2145;
        border-radius: 10px;
        color: #B7BCDD;
        font-size: 12px;
        font-weight: 700;
    }}
    QFrame#FeatureChip {{
        background: #171D3D;
        border: 1px solid #262D58;
        border-radius: 12px;
    }}
    QLabel#ChipText {{
        font-size: 12px;
        font-weight: 600;
        color: #C6CAE8;
    }}
    QLabel#VersionChip {{
        background: #241E55;
        color: #C4B2FF;
        border: 1px solid #3B3180;
        border-radius: 10px;
        padding: 4px 10px;
        font-size: 11px;
        font-weight: 700;
    }}
    QLabel#GuideTitle {{
        font-size: 14px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QLabel#GuideText {{
        font-size: 12px;
        color: #9298BD;
    }}

    /* ---------- Menus, dialogs, misc ---------- */
    QMenu {{
        background-color: #151A38;
        border: 1px solid #2A315C;
        border-radius: 10px;
        padding: 6px;
    }}
    QMenu::item {{
        padding: 9px 14px;
        border-radius: 8px;
        color: #D9DCF2;
        font-size: 13px;
        font-weight: 500;
        background: transparent;
        min-width: 140px;
    }}
    QMenu::item:selected {{
        background: #262C58;
        color: #FFFFFF;
    }}
    QMenu::separator {{
        height: 1px;
        background: #262C52;
        margin: 5px 8px;
    }}
    QDialog {{
        background-color: #10142D;
    }}
    QLabel#DialogTitle {{
        font-size: 19px;
        font-weight: 800;
        color: #FFFFFF;
    }}
    QLabel#DialogSubtitle {{
        font-size: 13px;
        color: #9298BD;
    }}
    QLabel#FieldLabel {{
        font-size: 13px;
        font-weight: 600;
        color: #C6CAE8;
    }}
    QLabel#ErrorLabel {{
        font-size: 12px;
        font-weight: 600;
        color: #FF8FA8;
    }}
    QLabel#PreviewImage {{
        background: #0E1229;
        border: 1.5px dashed #2E3666;
        border-radius: 16px;
    }}
    QLabel#WarnIcon {{
        background: #3D1A2A;
        border-radius: 26px;
    }}
    QLabel#PickerPath {{
        font-size: 12px;
        color: #A9AFD4;
        background: #121733;
        border: 1px solid #262D58;
        border-radius: 10px;
        padding: 6px 12px;
    }}
    QFrame#PickerPreviewBox {{
        background: #0E1229;
        border: 1.5px dashed #2E3666;
        border-radius: 16px;
    }}
    QLabel#PickerName {{
        font-size: 14px;
        font-weight: 700;
        color: #FFFFFF;
    }}
    QLabel#PickerMeta {{
        font-size: 12px;
        color: #8E94BA;
    }}
    QLabel#PickerEmpty {{
        font-size: 14px;
        font-weight: 600;
        color: #7E84A8;
    }}
    QListWidget#PickerGrid {{
        background: #121733;
        border: 1px solid #262D58;
        border-radius: 14px;
        outline: 0;
        padding: 8px;
        font-size: 12px;
    }}
    QListWidget#PickerGrid::item {{
        color: #C6CAE8;
        border: 1px solid transparent;
        border-radius: 12px;
        padding: 6px 2px;
    }}
    QListWidget#PickerGrid::item:hover {{
        background: #1A2044;
    }}
    QListWidget#PickerGrid::item:selected {{
        background: #241F55;
        border: 1px solid #7C5CFF;
        color: #FFFFFF;
    }}
    QPushButton#SmallButton[active="true"] {{
        background: #2A2358;
        border-color: #7C5CFF;
        color: #FFFFFF;
    }}
    QPushButton#PrimaryButton:disabled {{
        background: #262B52;
        color: #7E84A8;
    }}
    QMessageBox {{
        background-color: #10142D;
    }}
    QMessageBox QLabel {{
        color: #F4F3FF;
        background: transparent;
    }}
    QMessageBox QPushButton {{
        min-width: 90px;
    }}
    QToolTip {{
        background-color: #20264A;
        color: #F4F3FF;
        border: 1px solid #3A4173;
        border-radius: 6px;
        padding: 5px 8px;
        font-size: 12px;
    }}
    QScrollBar:vertical {{
        background: transparent;
        width: 10px;
        margin: 4px 2px;
    }}
    QScrollBar::handle:vertical {{
        background: #343B6E;
        border-radius: 3px;
        min-height: 30px;
    }}
    QScrollBar::handle:vertical:hover {{
        background: #4A5292;
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0;
    }}
    QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
        background: transparent;
    }}
    QScrollBar:horizontal {{
        background: transparent;
        height: 10px;
        margin: 2px 4px;
    }}
    QScrollBar::handle:horizontal {{
        background: #343B6E;
        border-radius: 3px;
        min-width: 30px;
    }}
    QScrollBar::handle:horizontal:hover {{
        background: #4A5292;
    }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0;
    }}
    QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
        background: transparent;
    }}
    """
