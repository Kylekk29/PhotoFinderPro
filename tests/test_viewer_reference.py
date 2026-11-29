"""Direct reference selection while reviewing search results."""
import os

import numpy as np
import pytest
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

from conftest import REF
from photofinder.ui import MainWindow, ViewerDialog

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


@pytest.mark.parametrize("use_shortcut", [False, True])
def test_viewer_uses_current_photo_as_reference(make_photo, use_shortcut):
    app = QApplication.instance() or QApplication([])
    first = str(make_photo("trip", "first.png", 5))
    second = str(make_photo("trip", "second.png", 6))
    got = []
    viewer = ViewerDialog(None, [(0.9, first), (0.8, second)], {}, 0, on_reference=got.append)
    viewer.show()
    app.processEvents()
    QTest.keyClick(viewer, Qt.Key_Right)
    if use_shortcut:
        QTest.keyClick(viewer, Qt.Key_R, Qt.ControlModifier)
        assert got == []
        QTest.keyClick(viewer, Qt.Key_R)
    else:
        viewer.btn_reference.click()
    assert got == [second]
    assert not viewer.isVisible()


def test_viewer_excludes_rejected_photo_from_reference_action(make_photo):
    app = QApplication.instance() or QApplication([])
    rejected = str(make_photo("trip", "rejected.png", 5))
    got = []
    viewer = ViewerDialog(None, [(0.9, rejected)], {}, 0, verdicts={rejected: "no"}, on_reference=got.append)
    viewer.show()
    app.processEvents()
    QTest.keyClick(viewer, Qt.Key_R)
    assert not viewer.btn_reference.isEnabled()
    assert not got
    viewer.close()


def test_empty_results_offer_missing_setup_actions(tmp_path, home, monkeypatch):
    QApplication.instance() or QApplication([])
    used = []
    monkeypatch.setattr(MainWindow, "add_refs", lambda _self: used.append("reference"))
    monkeypatch.setattr(MainWindow, "add_folder", lambda _self: used.append("folder"))
    win = MainWindow()
    refs = win.grid_ok.empty_add_refs
    folders = win.grid_ok.empty_add_folders
    assert not refs.isHidden() and not folders.isHidden()
    refs.click()
    folders.click()
    assert used == ["reference", "folder"]
    win.set_busy(True)
    assert refs.isHidden() and folders.isHidden()
    win._add_folder_item(str(tmp_path))
    win.set_busy(False)
    assert not refs.isHidden() and folders.isHidden()
    win.refs = np.vstack([REF])
    win._update_steps()
    assert refs.isHidden()
    win.close()
