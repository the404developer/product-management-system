from functools import lru_cache
from pathlib import Path

from PyQt6.QtCore import QByteArray, QRectF, Qt
from PyQt6.QtGui import QIcon, QPainter, QPainterPath, QPixmap
from PyQt6.QtSvg import QSvgRenderer

ASSETS_DIR = Path(__file__).resolve().parent
ICONS_DIR = ASSETS_DIR / "icons"
IMAGES_DIR = ASSETS_DIR / "images"
FONTS_DIR = ASSETS_DIR / "fonts"

DEFAULT_PRODUCT_IMAGE = IMAGES_DIR / "product.jpg"


def asset_path(*parts):
    return ASSETS_DIR.joinpath(*parts).as_posix()


@lru_cache(maxsize=256)
def load_svg_pixmap(name, width, height=None, color="#FFFFFF"):
    if not name.endswith(".svg"):
        name = f"{name}.svg"
    path = ICONS_DIR / name
    if not path.exists():
        return QPixmap()
    data = path.read_text(encoding="utf-8").replace("currentColor", color)
    renderer = QSvgRenderer(QByteArray(data.encode("utf-8")))
    if not renderer.isValid():
        return QPixmap()
    height = width if height is None else height
    pixmap = QPixmap(width, height)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    renderer.render(painter, QRectF(0, 0, width, height))
    painter.end()
    return pixmap


def load_icon(name, color="#FFFFFF", size=20):
    icon = QIcon()
    for scale in (1, 2):
        icon.addPixmap(load_svg_pixmap(name, size * scale, size * scale, color))
    return icon


def resolve_product_image(image):
    if image:
        path = Path(image)
        if path.exists():
            return str(path)
    return str(DEFAULT_PRODUCT_IMAGE)


@lru_cache(maxsize=128)
def rounded_pixmap(image, size, radius):
    source = resolve_product_image(image)
    pixmap = QPixmap(source)
    if pixmap.isNull():
        return QPixmap()
    scaled = pixmap.scaled(
        size, size,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )
    x = max(0, (scaled.width() - size) // 2)
    y = max(0, (scaled.height() - size) // 2)
    cropped = scaled.copy(x, y, size, size)

    result = QPixmap(size, size)
    result.fill(Qt.GlobalColor.transparent)
    painter = QPainter(result)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
    clip = QPainterPath()
    clip.addRoundedRect(QRectF(0, 0, size, size), radius, radius)
    painter.setClipPath(clip)
    painter.drawPixmap(0, 0, cropped)
    painter.end()
    return result
