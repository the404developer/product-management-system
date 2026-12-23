
APP_STYLESHEET = """
* {
    font-family: "Vazirmatn";
}

QMainWindow, QWidget#Root {
    background-color: #090D1A;
    color: #F3F5FC;
}

QFrame#Sidebar {
    background-color: #0D1425;
    border-left: 1px solid #263653;
    border-radius: 18px;
}

QFrame#Panel, QFrame#MetricCard {
    background-color: #111B30;
    border: 1px solid #293957;
    border-radius: 18px;
}

QLabel {
    color: #F3F5FC;
    background: transparent;
}

QLabel#PageTitle {
    font-size: 24px;
    font-weight: bold;
}

QLabel#SectionTitle {
    font-size: 16px;
    font-weight: bold;
}

QLabel#Muted {
    color: #91A0BB;
    font-size: 11px;
}

QLabel#MetricValue {
    font-size: 26px;
    font-weight: bold;
    color: #FFFFFF;
}

QPushButton {
    background-color: #202D49;
    border: 1px solid #354766;
    border-radius: 10px;
    padding: 10px 16px;
    color: #FFFFFF;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #34446A;
    border-color: #A78BFA;
}

QPushButton#PrimaryButton {
    background-color: #7C3AED;
    border: 1px solid #A78BFA;
    color: white;
}

QPushButton#PrimaryButton:hover {
    background-color: #8B5CF6;
}

QPushButton#NavButton {
    background-color: transparent;
    border: none;
    color: #AAB7D0;
    text-align: right;
    padding: 13px;
}

QPushButton#NavButton:hover {
    background-color: #1B2945;
    color: white;
}

QPushButton#NavButton[active="true"] {
    background-color: #34245F;
    border: 1px solid #7655C7;
    color: white;
}

QLineEdit, QComboBox, QSpinBox {
    background-color: #0C1426;
    border: 1px solid #344565;
    border-radius: 10px;
    padding: 11px;
    color: white;
}

QLineEdit:focus {
    border: 1px solid #A78BFA;
}

QTableWidget {
    background-color: #101A2E;
    alternate-background-color: #14213A;
    border: 1px solid #293957;
    border-radius: 13px;
    gridline-color: #263652;
    selection-background-color: #392B69;
    selection-color: white;
}

QTableWidget::item {
    padding: 12px;
    border-bottom: 1px solid #25334D;
}

QHeaderView::section {
    background-color: #1A2945;
    color: #C5D0E5;
    padding: 13px;
    border: none;
    font-weight: bold;
}

QScrollBar:vertical {
    background: #0D1425;
    width: 8px;
}

QScrollBar::handle:vertical {
    background: #53658A;
    border-radius: 4px;
}

QDialog {
    background-color: #10182B;
}
"""
