"""Regression checks for selecting faces in a crowded reference photo."""
import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PySide6")

from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QPushButton, QScrollArea

from photofinder.i18n import tr
from photofinder.ui.dialogs import FacePickerDialog


def test_face_picker_scrolls_to_late_keyboard_choices(make_photo):
    app = QApplication.instance() or QApplication([])
    path = make_photo("refs", "group.png", 5, (1600, 900))
    boxes = [(50 + 75 * i, 250, 50, 50) for i in range(18)]
    dialog = FacePickerDialog(None, str(path), boxes)
    dialog.resize(480, 400)
    dialog.show()
    app.processEvents()

    assert dialog.width() == 480
    assert dialog.height() == 400
    _, choices = dialog.findChildren(QScrollArea)
    assert choices.verticalScrollBar().maximum() > 0
    buttons = {button.text(): button for button in dialog.findChildren(QPushButton)}
    buttons[tr("揀第 {n} 個", n=1)].setFocus()
    for n in range(1, len(boxes)):
        QTest.keyClick(buttons[tr("揀第 {n} 個", n=n)], Qt.Key_Tab)
    last = buttons[tr("揀第 {n} 個", n=len(boxes))]
    assert last.hasFocus()
    assert choices.verticalScrollBar().value() > 0
    QTest.keyClick(last, Qt.Key_Return)
    assert dialog.choice == len(boxes) - 1


def test_face_picker_click_uses_scaled_preview_coordinates(make_photo):
    app = QApplication.instance() or QApplication([])
    path = make_photo("refs", "group.png", 5, (1600, 900))
    dialog = FacePickerDialog(None, str(path), [(100, 100, 100, 100), (200, 100, 100, 100)])
    dialog.show()
    app.processEvents()

    assert dialog.scale < 1
    point = QPoint(round(250 * dialog.scale), round(150 * dialog.scale))
    QTest.mouseClick(dialog.label, Qt.LeftButton, pos=point)
    assert dialog.choice == 1
