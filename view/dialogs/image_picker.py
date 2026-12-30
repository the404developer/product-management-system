import os
from pathlib import Path

from PyQt6.QtCore import QEvent, QSize, QStandardPaths, Qt
from PyQt6.QtGui import QFontMetrics, QIcon, QImageReader
from PyQt6.QtWidgets import (
    QDialog, QFrame, QHBoxLayout, QLabel, QListView, QListWidget,
    QListWidgetItem, QPushButton, QVBoxLayout, QWidget
)

from view.assets import load_icon, load_svg_pixmap, rounded_pixmap
from view.formatting import fa_digits, fa_number

IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp", ".bmp")
PATH_ROLE = Qt.ItemDataRole.UserRole
KIND_ROLE = Qt.ItemDataRole.UserRole + 1
SKIP_WINDOWS_USERS = {
    "Public", "Default", "Default User", "All Users", "WsiAccount", "desktop.ini"
}


def _windows_user_dir():
    win_users = Path("/mnt/c/Users")
    if not win_users.is_dir():
        return None
    candidates = []
    for user_dir in sorted(win_users.iterdir()):
        if not user_dir.is_dir() or user_dir.name in SKIP_WINDOWS_USERS:
            continue
        if not (user_dir / "Desktop").is_dir() and not (user_dir / "Pictures").is_dir():
            continue
        candidates.append(user_dir)
    if not candidates:
        return None
    env_user = os.environ.get("USER", "").replace("_", " ").casefold()
    for user_dir in candidates:
        if user_dir.name.casefold() == env_user:
            return user_dir
    return candidates[0]


def _location_candidates():
    candidates = [
        ("خانه", Path.home()),
        ("تصاویر", Path(QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.PicturesLocation
        ))),
        ("میزکار", Path(QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.DesktopLocation
        ))),
        ("دانلودها", Path(QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.DownloadLocation
        ))),
    ]

    windows_user = _windows_user_dir()
    if windows_user is not None:
        for label, sub in (
            ("تصاویر (ویندوز)", "Pictures"),
            ("میزکار (ویندوز)", "Desktop"),
            ("دانلودها (ویندوز)", "Downloads"),
        ):
            folder = windows_user / sub
            if folder.is_dir():
                candidates.append((label, folder))

    locations = []
    seen = set()
    for label, folder in candidates:
        if not folder.is_dir() or folder in seen:
            continue
        seen.add(folder)
        locations.append((label, folder))
    return locations


class ImagePickerDialog(QDialog):
    def __init__(self, parent=None, start_dir=None):
        super().__init__(parent)
        self.setWindowTitle("انتخاب تصویر")
        self.setModal(True)
        self.setFixedSize(880, 600)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self._locations = _location_candidates()
        self._current_dir = self._resolve_start_dir(start_dir)
        self._selected_image = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(14)

        layout.addLayout(self._build_header())
        layout.addLayout(self._build_nav())
        layout.addLayout(self._build_body(), 1)
        layout.addLayout(self._build_buttons())

        self._populate()

    @classmethod
    def pick(cls, parent=None, start_dir=None):
        dialog = cls(parent, start_dir=start_dir)
        if dialog.exec() == QDialog.DialogCode.Accepted and dialog.selected_path():
            return str(dialog.selected_path())
        return None

    def _resolve_start_dir(self, start_dir):
        if start_dir:
            path = Path(start_dir)
            if path.is_file():
                path = path.parent
            if path.is_dir():
                return path
        for label, folder in self._locations:
            if label.startswith("تصاویر"):
                return folder
        if self._locations:
            return self._locations[0][1]
        return Path.home()

    def _build_header(self):
        row = QHBoxLayout()
        row.setSpacing(14)

        icon = QLabel()
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setFixedSize(48, 48)
        icon.setPixmap(load_svg_pixmap("image", 22, 22, "#FFFFFF"))
        icon.setStyleSheet(
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
            "stop:0 #7B5BF0, stop:1 #A98BFF); border-radius: 15px;"
        )

        text_col = QVBoxLayout()
        text_col.setSpacing(2)
        title = QLabel("انتخاب تصویر محصول")
        title.setObjectName("DialogTitle")
        subtitle = QLabel("یک تصویر JPG یا PNG از رایانه انتخاب کنید.")
        subtitle.setObjectName("DialogSubtitle")
        text_col.addWidget(title)
        text_col.addWidget(subtitle)

        row.addWidget(icon)
        row.addLayout(text_col, 1)
        return row

    def _build_nav(self):
        row = QHBoxLayout()
        row.setSpacing(8)
        self._location_buttons = []

        for label, folder in self._locations:
            button = QPushButton(label)
            button.setObjectName("SmallButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setIcon(load_icon("folder", "#B7A6FF", 15))
            button.setIconSize(QSize(15, 15))
            button.clicked.connect(
                lambda checked=False, target=folder: self._navigate(target)
            )
            row.addWidget(button)
            self._location_buttons.append((button, folder))

        row.addStretch(1)

        self._up_button = QPushButton("پوشه بالاتر")
        self._up_button.setObjectName("SmallButton")
        self._up_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self._up_button.setIcon(load_icon("arrow-up", "#C6CAE8", 15))
        self._up_button.setIconSize(QSize(15, 15))
        self._up_button.clicked.connect(self._go_up)
        row.addWidget(self._up_button)
        return row

    def _build_body(self):
        row = QHBoxLayout()
        row.setSpacing(14)

        grid_col = QVBoxLayout()
        grid_col.setSpacing(8)

        self.path_label = QLabel("")
        self.path_label.setObjectName("PickerPath")
        grid_col.addWidget(self.path_label)

        self.grid = QListWidget()
        self.grid.setObjectName("PickerGrid")
        self.grid.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.grid.setViewMode(QListView.ViewMode.IconMode)
        self.grid.setIconSize(QSize(92, 92))
        self.grid.setGridSize(QSize(132, 136))
        self.grid.setResizeMode(QListView.ResizeMode.Adjust)
        self.grid.setMovement(QListView.Movement.Static)
        self.grid.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        self.grid.setWordWrap(False)
        self.grid.setTextElideMode(Qt.TextElideMode.ElideMiddle)
        self.grid.setUniformItemSizes(True)
        self.grid.setSpacing(4)
        self.grid.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.grid.currentItemChanged.connect(self._on_current_changed)
        self.grid.itemActivated.connect(self._on_item_activated)
        grid_col.addWidget(self.grid, 1)

        self.empty_overlay = QLabel("این پوشه خالی است", self.grid.viewport())
        self.empty_overlay.setObjectName("PickerEmpty")
        self.empty_overlay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_overlay.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )
        self.empty_overlay.hide()
        self.grid.viewport().installEventFilter(self)

        preview_col = QVBoxLayout()
        preview_col.setContentsMargins(0, 0, 0, 0)
        preview_col.setSpacing(8)

        preview_box = QFrame()
        preview_box.setObjectName("PickerPreviewBox")
        preview_box.setFixedSize(226, 214)
        preview_layout = QVBoxLayout(preview_box)
        preview_layout.setContentsMargins(10, 10, 10, 10)
        self.preview_label = QLabel()
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        preview_layout.addWidget(self.preview_label)
        preview_col.addWidget(preview_box)

        self.name_label = QLabel("")
        self.name_label.setObjectName("PickerName")
        self.name_label.setFixedWidth(226)
        self.meta_label = QLabel("")
        self.meta_label.setObjectName("PickerMeta")
        self.meta_label.setFixedWidth(226)
        self.meta_label.setWordWrap(True)
        preview_col.addWidget(self.name_label)
        preview_col.addWidget(self.meta_label)
        preview_col.addStretch(1)

        preview_holder = QWidget()
        preview_holder.setFixedWidth(226)
        preview_holder.setLayout(preview_col)

        row.addLayout(grid_col, 1)
        row.addWidget(preview_holder)
        return row

    def _build_buttons(self):
        row = QHBoxLayout()
        row.setSpacing(10)

        self.confirm_button = QPushButton("انتخاب تصویر")
        self.confirm_button.setObjectName("PrimaryButton")
        self.confirm_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.confirm_button.setIcon(load_icon("check", "#FFFFFF", 17))
        self.confirm_button.setIconSize(QSize(17, 17))
        self.confirm_button.setMinimumWidth(170)
        self.confirm_button.setEnabled(False)
        self.confirm_button.clicked.connect(self.accept)

        cancel = QPushButton("انصراف")
        cancel.setObjectName("SecondaryButton")
        cancel.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel.setMinimumWidth(110)
        cancel.setDefault(True)
        cancel.clicked.connect(self.reject)

        row.addWidget(self.confirm_button)
        row.addWidget(cancel)
        row.addStretch(1)
        return row

    def selected_path(self):
        return self._selected_image

    def _navigate(self, folder):
        folder = Path(folder)
        if not folder.is_dir():
            return
        self._current_dir = folder
        self._populate()

    def _go_up(self):
        parent = self._current_dir.parent
        if parent != self._current_dir:
            self._navigate(parent)

    def _update_active_chip(self):
        for button, folder in self._location_buttons:
            button.setProperty("active", folder == self._current_dir)
            button.style().unpolish(button)
            button.style().polish(button)

    def _update_path_label(self):
        self.path_label.ensurePolished()
        text = str(self._current_dir)
        metrics = QFontMetrics(self.path_label.font())
        width = max(120, self.path_label.width() - 4)
        self.path_label.setText(
            metrics.elidedText(text, Qt.TextElideMode.ElideMiddle, width)
        )
        self.path_label.setToolTip(text)

    def _populate(self):
        self.grid.blockSignals(True)
        self.grid.clear()
        self.grid.blockSignals(False)

        folders = []
        images = []
        try:
            children = list(self._current_dir.iterdir())
        except OSError:
            children = []
        for entry in children:
            if entry.name.startswith("."):
                continue
            if entry.is_dir():
                folders.append(entry)
            elif entry.is_file() and entry.suffix.lower() in IMAGE_SUFFIXES:
                images.append(entry)
        folders.sort(key=lambda p: p.name.casefold())
        images.sort(key=lambda p: p.name.casefold())

        folder_icon = QIcon(load_svg_pixmap("folder", 92, 92, "#8B7BFF"))
        for folder in folders:
            item = QListWidgetItem(folder_icon, folder.name)
            item.setData(PATH_ROLE, str(folder))
            item.setData(KIND_ROLE, "folder")
            item.setToolTip(str(folder))
            self.grid.addItem(item)

        for image in images:
            item = QListWidgetItem(
                QIcon(rounded_pixmap(str(image), 92, 18)), image.name
            )
            item.setData(PATH_ROLE, str(image))
            item.setData(KIND_ROLE, "image")
            item.setToolTip(str(image))
            self.grid.addItem(item)

        self._reset_preview()
        self._update_path_label()
        self._update_active_chip()
        self._up_button.setEnabled(self._current_dir.parent != self._current_dir)
        self.empty_overlay.setVisible(not folders and not images)
        self.empty_overlay.setGeometry(self.grid.viewport().rect())
        if folders or images:
            self.grid.scrollToTop()

    def _reset_preview(self):
        self._selected_image = None
        self.confirm_button.setEnabled(False)
        self.preview_label.setPixmap(load_svg_pixmap("image", 54, 54, "#353D6E"))
        self.name_label.setText("تصویری انتخاب نشده")
        self.meta_label.setText("برای مشاهده پیش‌نمایش\nیک تصویر را انتخاب کنید")

    def _on_current_changed(self, current, previous=None):
        path = current.data(PATH_ROLE) if current else None
        kind = current.data(KIND_ROLE) if current else None

        if kind == "folder":
            folder = Path(path)
            self._selected_image = None
            self.confirm_button.setEnabled(False)
            self.preview_label.setPixmap(load_svg_pixmap("folder", 76, 76, "#6C5CE0"))
            self.name_label.setText(self._elided_name(folder.name))
            self.meta_label.setText("پوشه\nبرای باز کردن دوبار کلیک کنید")
            return

        if kind != "image":
            self._reset_preview()
            return

        image = Path(path)
        self._selected_image = image
        self.confirm_button.setEnabled(True)
        self.preview_label.setPixmap(rounded_pixmap(str(image), 190, 20))
        self.name_label.setText(self._elided_name(image.name))

        meta_lines = []
        size = QImageReader(str(image)).size()
        if size.isValid():
            meta_lines.append(
                f"{fa_digits(size.width())} × {fa_digits(size.height())} پیکسل"
            )
        try:
            kilobytes = max(1, image.stat().st_size // 1024)
            meta_lines.append(f"{fa_number(kilobytes)} کیلوبایت")
        except OSError:
            pass
        self.meta_label.setText("\n".join(meta_lines))

    def _elided_name(self, name):
        self.name_label.ensurePolished()
        metrics = QFontMetrics(self.name_label.font())
        return metrics.elidedText(name, Qt.TextElideMode.ElideMiddle, 222)

    def _on_item_activated(self, item):
        kind = item.data(KIND_ROLE)
        path = Path(item.data(PATH_ROLE))
        if kind == "folder":
            self._navigate(path)
        elif kind == "image":
            self._selected_image = path
            self.accept()

    def eventFilter(self, obj, event):
        if obj is self.grid.viewport() and event.type() == QEvent.Type.Resize:
            self.empty_overlay.setGeometry(self.grid.viewport().rect())
        return super().eventFilter(obj, event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._update_path_label()
