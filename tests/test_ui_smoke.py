"""Headless UI smoke test: builds the window, scans a synthetic folder in the worker thread, checks results.

Uses the Qt 'offscreen' platform, a fake engine and solid-colour images. No real faces, no personal photos.
"""
import csv
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import numpy as np
import pytest

pytest.importorskip("PySide6")
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from conftest import FakeEngine, REF, snap


def _wait(app, cond, ms=15000):
    import time
    end = time.time() + ms / 1000
    while time.time() < end and not cond():
        app.processEvents()
        time.sleep(0.01)
    return cond()


def test_window_scan_end_to_end(tmp_path, make_photo, home):
    from photofinder import ui
    app = QApplication.instance() or QApplication([])
    photos = [make_photo("trip", "a.png", 5), make_photo("trip", "b.png", 6), make_photo("trip", "c.png", 7)]
    before = {p: snap(p) for p in photos}
    win = ui.MainWindow()
    win._engine = FakeEngine()
    win.refs, win.ref_paths = np.vstack([REF]), ["ref.png"]
    win._add_folder_item(str(tmp_path / "trip"))
    win.out_edit.setText(str(tmp_path / "found"))
    win.start_scan()
    assert _wait(app, lambda: win.worker is not None and win.worker.isFinished())
    app.processEvents()
    assert len(win.grid_ok.items) == 1 and len(win.grid_maybe.items) == 1
    run_dir = tmp_path / "found" / os.path.basename(win.run["run_dir"])   # each search gets its own folder
    assert (run_dir / "confirmed" / "trip" / "a.png").exists()
    assert {p: snap(p) for p in photos} == before
    win.close()


def test_scan_refuses_output_inside_photo_folder(tmp_path, make_photo, home, monkeypatch):
    from photofinder import ui
    app = QApplication.instance() or QApplication([])
    make_photo("trip", "a.png", 5)
    shown = []
    monkeypatch.setattr(ui.QMessageBox, "critical", lambda *a, **k: shown.append(a[2]))
    win = ui.MainWindow()
    win._engine = FakeEngine()
    win.refs = np.vstack([REF])
    win._add_folder_item(str(tmp_path / "trip"))
    win.out_edit.setText(str(tmp_path / "trip" / "found"))
    win.start_scan()
    assert shown and "inside a scanned folder" in shown[0]
    assert not (tmp_path / "trip" / "found").exists()
    win.close()


def test_bulk_review_applies_to_active_tab_only(tmp_path, make_photo, home):
    from photofinder import ui
    app = QApplication.instance() or QApplication([])
    confirmed = str(make_photo("trip", "match.png", 5))
    review = str(make_photo("trip", "review.png", 6))
    win = ui.MainWindow()
    win._engine = FakeEngine()
    win.refs = np.vstack([REF])
    win._add_folder_item(str(tmp_path / "trip"))
    win.out_edit.setText(str(tmp_path / "found"))
    win.start_scan()
    assert _wait(app, lambda: win.worker.isFinished())
    app.processEvents()
    win.tabs.setCurrentWidget(win.grid_ok)
    win.grid_ok.view.item(0).setSelected(True)
    assert win._selected() == [confirmed]
    win.tabs.setCurrentWidget(win.grid_maybe)
    assert not win._selected()
    win.grid_maybe.view.item(0).setSelected(True)
    win._mark_selected("no")
    assert win.index.verdicts(win.run["id"]) == {review: "no"}
    win.close()


def test_unchecked_report_and_empty_selection_respect_folder_scope(tmp_path, make_photo, home, monkeypatch):
    from photofinder import ui
    app = QApplication.instance() or QApplication([])
    match = make_photo("trip", "match.png", 5)
    unreadable = make_photo("trip", "unreadable.png", 0)
    outside = make_photo("trips", "outside.png", 0)
    win = ui.MainWindow()
    win.refs = np.vstack([REF])
    win._add_folder_item(str(match.parent))
    output = tmp_path / "found"
    win.out_edit.setText(str(output))
    box, score, face = FakeEngine().faces(np.full((1, 1, 3), 5))[0]
    win.index.save(str(match), 0, 0, "ok", "fake/v1", [(box, score, face)])
    win.index.save(str(unreadable), 0, 0, "error", "fake/v1")
    win.index.save(str(outside), 0, 0, "error", "fake/v1")
    win.refresh_results()
    assert len(win.grid_ok.items) == 1
    win.export_unchecked()
    report, = output.glob("unchecked_photos*.csv")
    with report.open(encoding="utf-8-sig", newline="") as file:
        assert list(csv.DictReader(file)) == [{"path": str(unreadable), "status": "error"}]
    win.folder_list.item(0).setCheckState(Qt.Unchecked)
    win.refresh_results()
    assert not win.grid_ok.items
    empty = []
    monkeypatch.setattr(ui.QMessageBox, "information", lambda *a: empty.append(a[-1]))
    win.export_unchecked()
    assert empty and list(output.glob("unchecked_photos*.csv")) == [report]
    win.close()
