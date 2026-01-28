from __future__ import annotations

import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from cuteelide import cuteelide

LONG_TEXT = "A sentence that refuses to be small, and loves it anyway"


class PaintElideWidget(QFrame):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._text = LONG_TEXT
        self._options = cuteelide.options(mode="middle", align="left")
        self.setMinimumHeight(36)

    def setText(self, text: str) -> None:
        self._text = text
        self.update()

    def setElideMode(self, mode: Qt.TextElideMode) -> None:
        self._options = cuteelide.options(
            mode=mode, align=self._options.alignment, padding=self._options.padding
        )
        self.update()

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        from PySide6.QtGui import QPainter

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
        cuteelide.paint(
            painter,
            rect=self.contentsRect(),
            text=self._text,
            font=self.font(),
            palette=self.palette(),
            mode=self._options.mode,
            align=self._options.alignment,
            padding=self._options.padding,
        )


class DemoWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("CuteElide Demo")
        self.resize(960, 540)

        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        header = QLabel("Elision playground — resize me and watch the magic")
        header.setFont(QFont(header.font().family(), header.font().pointSize() + 2))
        layout.addWidget(header)

        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(8)
        layout.addLayout(grid)

        self.right_label = cuteelide.label(text=LONG_TEXT, mode="right", parent=self)

        self.left_label = cuteelide.label(text=LONG_TEXT, mode="left", parent=self)

        self.middle_label = cuteelide.label(text=LONG_TEXT, mode="middle", parent=self)

        grid.addWidget(QLabel("Right"), 0, 0)
        grid.addWidget(self.right_label, 0, 1)
        grid.addWidget(QLabel("Left"), 1, 0)
        grid.addWidget(self.left_label, 1, 1)
        grid.addWidget(QLabel("Middle"), 2, 0)
        grid.addWidget(self.middle_label, 2, 1)

        custom = QLabel("Custom paint helper")
        layout.addWidget(custom)

        self.custom_widget = PaintElideWidget(self)
        self.custom_widget.setFrameShape(QFrame.StyledPanel)
        layout.addWidget(self.custom_widget)

        controls = QVBoxLayout()
        layout.addLayout(controls)

        slider_row = QGridLayout()
        controls.addLayout(slider_row)
        slider_row.addWidget(QLabel("Box width"), 0, 0)
        self.width_slider = QSlider(Qt.Horizontal)
        self.width_slider.setRange(200, 800)
        self.width_slider.setValue(520)
        slider_row.addWidget(self.width_slider, 0, 1)

        self.box = cuteelide.label(text=LONG_TEXT, mode="right", parent=self)
        self.box.setFrameShape(QFrame.StyledPanel)
        self.box.setFixedWidth(self.width_slider.value())
        controls.addWidget(self.box)

        buttons = QGridLayout()
        controls.addLayout(buttons)
        self.mode_right = QPushButton("Right")
        self.mode_left = QPushButton("Left")
        self.mode_middle = QPushButton("Middle")
        buttons.addWidget(self.mode_right, 0, 0)
        buttons.addWidget(self.mode_left, 0, 1)
        buttons.addWidget(self.mode_middle, 0, 2)

        self.width_slider.valueChanged.connect(self._on_width_change)
        self.mode_right.clicked.connect(lambda: self._set_mode(Qt.ElideRight))
        self.mode_left.clicked.connect(lambda: self._set_mode(Qt.ElideLeft))
        self.mode_middle.clicked.connect(lambda: self._set_mode(Qt.ElideMiddle))

    def _on_width_change(self, value: int) -> None:
        self.box.setFixedWidth(value)
        self.box.update()

    def _set_mode(self, mode: Qt.TextElideMode) -> None:
        self.box.setElideMode(mode)
        self.custom_widget.setElideMode(mode)


def main() -> int:
    app = QApplication(sys.argv)
    window = DemoWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
