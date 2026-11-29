"""Look of the app: one set of colour tokens per mode (dark / light) and one stylesheet built from them."""
GOOD = "#22c55e"
WARN = "#f59e0b"
DANGER = "#ef4444"
ACCENT = "#82aaff"

PALETTES = {
    "dark": {
        "bg": "#10141c", "panel": "#151b25", "card": "#1a2230", "raised": "#222d3d", "hover": "#2b394d",
        "border": "#303c50", "border_hi": "#485976", "text": "#f1f5fc", "muted": "#b0bfd4", "faint": "#8998b0",
        "accent": ACCENT, "accent_soft": "#293f65", "focus": "#a4c3ff", "selection_text": "#10141c",
        "primary": "#245ac8", "primary_hover": "#2b64d4", "primary_down": "#214ba1",
        "good_text": "#a1e5b4", "good_bg": "#1d3a32", "good_border": "#436955",
        "error_text": "#ffb1ae", "error_bg": "#442b37", "error_border": "#80535a",
        "thumb": "#222d3d", "viewer": "#0c121c", "scroll": "#53627b", "tooltip": "#0c111a",
    },
    "light": {
        "bg": "#f1f4f9", "panel": "#f8faff", "card": "#ffffff", "raised": "#eaf0f8", "hover": "#dfe8f5",
        "border": "#d5dfed", "border_hi": "#b1bfd3", "text": "#19263a", "muted": "#4c5e79", "faint": "#5d6e87",
        "accent": "#2659c2", "accent_soft": "#dce8fb", "focus": "#2659c2", "selection_text": "#ffffff",
        "primary": "#245ac8", "primary_hover": "#1d4ba9", "primary_down": "#183d8a",
        "good_text": "#19653b", "good_bg": "#e3f3e9", "good_border": "#9bbda7",
        "error_text": "#9e3336", "error_bg": "#fbe7e9", "error_border": "#dfa6aa",
        "thumb": "#e5ebf4", "viewer": "#0c121c", "scroll": "#a5b5ca", "tooltip": "#19263a",
    },
}

mode = "dark"
C = dict(PALETTES["dark"])


def set_mode(m):
    """Switch the colour tokens in place (C stays the same dict, so modules holding it see the change)."""
    global mode
    mode = m if m in PALETTES else "dark"
    C.clear()
    C.update(PALETTES[mode])


def qss():
    c = C
    return f"""
QWidget {{ background: {c['bg']}; color: {c['text']}; }}
QLabel {{ background: transparent; }}
QToolTip {{ background: {c['tooltip']}; color: #ffffff; border: none; padding: 5px 9px; border-radius: 6px; }}

QFrame#topbar {{ background: {c['panel']}; border-bottom: 1px solid {c['border']}; }}
QFrame#sidebar {{ background: {c['panel']}; border-right: 1px solid {c['border']}; }}
QFrame#footer {{ background: {c['panel']}; border-top: 1px solid {c['border']}; }}
QScrollArea#sidescroll, QWidget#sideinner {{ background: {c['panel']}; border: none; }}
QFrame#topbar QLabel, QFrame#footer QWidget {{ background: transparent; }}

QLabel#brand {{ font-size: 17px; font-weight: 700; }}
QLabel#brandsub {{ color: {c['muted']}; font-size: 11px; }}
QLabel#section {{ font-size: 14px; font-weight: 700; }}
QLabel#hint {{ color: {c['muted']}; font-size: 12px; }}
QLabel#faint {{ color: {c['faint']}; font-size: 11px; }}
QLabel#value {{ color: {c['text']}; font-weight: 700; min-width: 36px; }}
QLabel#empty {{ color: {c['muted']}; font-size: 14px; }}
QLabel#emptytitle {{ color: {c['text']}; font-size: 23px; font-weight: 700; }}
QLabel#status {{ color: {c['muted']}; font-size: 12px; }}
QLabel#stepnum {{ background: {c['raised']}; color: {c['muted']}; border-radius: 11px; font-weight: 700;
                  font-size: 11px; min-width: 22px; max-width: 22px; min-height: 22px; max-height: 22px; }}
QLabel#stepnum[done="true"] {{ background: #22744a; color: #ffffff; }}
QLabel#bignum {{ font-size: 22px; font-weight: 700; }}
QLabel#statlabel {{ color: {c['muted']}; font-size: 11px; }}

QFrame#card {{ background: {c['card']}; border: 1px solid {c['border']}; border-radius: 12px; }}
QFrame#card QWidget {{ background: transparent; }}
QFrame#card QListWidget, QFrame#card QLineEdit {{ background: {c['raised']}; }}
QFrame#scanpanel {{ background: {c['card']}; border: 1px solid {c['border']}; border-radius: 14px; }}
QFrame#scanpanel QWidget {{ background: transparent; }}
QFrame#selbar {{ background: {c['raised']}; border: 1px solid {c['accent']}; border-radius: 14px; }}
QFrame#selbar QWidget {{ background: transparent; }}
QFrame#selbar QLabel {{ font-weight: 700; }}
QFrame#namebox {{ background: {c['raised']}; border: 1px solid {c['border']}; border-radius: 10px; }}
QFrame#namebox QLineEdit {{ background: transparent; border: none; font-size: 14px; font-weight: 600; padding: 4px; }}
QFrame#namebox QWidget {{ background: transparent; }}
QFrame#resultsbar {{ background: {c['panel']}; border: 1px solid {c['border']}; border-radius: 10px; }}
QFrame#resultsbar QLabel {{ background: transparent; }}
QLabel#toast {{ background: {c['tooltip']}; color: #ffffff; border-radius: 12px;
                padding: 11px 18px; font-weight: 600; border: 1px solid {c['border_hi']}; }}
QLabel#dropveil {{ background: {c['accent_soft']}; border: 2px dashed {c['accent']}; border-radius: 14px;
                   color: {c['text']}; font-size: 20px; font-weight: 700; }}

QPushButton {{ background: {c['raised']}; border: 1px solid {c['border']}; border-radius: 9px; padding: 7px 14px;
               font-weight: 600; }}
QPushButton:hover {{ background: {c['hover']}; border-color: {c['border_hi']}; }}
QPushButton:pressed {{ background: {c['border']}; }}
QPushButton:disabled {{ color: {c['faint']}; background: {c['panel']}; border-color: {c['border']}; }}
QPushButton#primary {{ background: {c['primary']}; color: #ffffff; border: 1px solid {c['primary']};
                       font-weight: 700; padding: 8px 21px; }}
QPushButton#primary:hover {{ background: {c['primary_hover']}; }}
QPushButton#primary:pressed {{ background: {c['primary_down']}; }}
QPushButton#primary:disabled {{ background: {c['raised']}; color: {c['faint']}; border-color: {c['border']}; }}
QPushButton#danger {{ color: {c['error_text']}; background: transparent; border-color: {c['error_border']}; }}
QPushButton#danger:hover {{ background: {c['error_bg']}; }}
QPushButton#danger:disabled {{ color: {c['faint']}; border-color: {c['border']}; }}
QPushButton#ghost {{ background: transparent; border-color: transparent; color: {c['muted']}; padding: 6px 9px; }}
QPushButton#ghost:hover {{ color: {c['text']}; background: {c['hover']}; }}
QPushButton#ghost:checked {{ color: {c['text']}; background: {c['accent_soft']}; }}
QPushButton#ghost:disabled {{ color: {c['faint']}; }}
QPushButton#icon {{ background: transparent; border: 1px solid transparent; border-radius: 9px; padding: 6px; }}
QPushButton#icon:hover {{ background: {c['hover']}; }}
QPushButton#yes {{ background: {c['good_bg']}; color: {c['good_text']}; border-color: {c['good_border']}; }}
QPushButton#no {{ background: {c['error_bg']}; color: {c['error_text']}; border-color: {c['error_border']}; }}
QPushButton#yes:hover {{ border-color: {c['good_text']}; }}
QPushButton#no:hover {{ border-color: {c['error_text']}; }}
QPushButton#yes:disabled, QPushButton#no:disabled {{ background: transparent; color: {c['faint']}; border-color: {c['border']}; }}
QPushButton#seg {{ background: transparent; border-color: transparent; border-radius: 7px; padding: 5px 3px; color: {c['muted']}; }}
QPushButton#seg:hover {{ color: {c['text']}; }}
QPushButton#seg:checked {{ background: {c['card']}; color: {c['text']}; border: 1px solid {c['border_hi']}; }}
QFrame#segbar {{ background: {c['raised']}; border-radius: 9px; }}
QFrame#segbar QWidget {{ background: transparent; }}
QPushButton:focus, QPushButton#danger:focus, QPushButton#ghost:focus, QPushButton#icon:focus,
QPushButton#yes:focus, QPushButton#no:focus, QPushButton#seg:focus {{ border-color: {c['focus']}; }}
QPushButton#primary:focus {{ border-color: #ffffff; }}

QLineEdit {{ background: {c['raised']}; border: 1px solid {c['border']}; border-radius: 9px; padding: 7px 9px;
             selection-background-color: {c['accent']}; selection-color: {c['selection_text']}; }}
QLineEdit:focus {{ border-color: {c['focus']}; }}
QFrame#namebox QLineEdit:focus {{ border: 1px solid {c['focus']}; border-radius: 6px; padding: 3px; }}
QListWidget {{ background: {c['raised']}; border: 1px solid {c['border']}; border-radius: 10px; padding: 4px; outline: 0; }}
QListWidget#grid, QListWidget#avatars, QListWidget#history {{ background: transparent; border: none; }}
QListWidget::item {{ border-radius: 8px; padding: 3px; color: {c['text']}; }}
QListWidget::item:selected {{ background: {c['accent_soft']}; color: {c['text']}; }}
QListWidget::item:hover:!selected {{ background: {c['hover']}; }}
QListWidget#grid::item {{ padding: 4px; border-radius: 14px; border: 2px solid transparent; }}
QListWidget#grid::item:selected {{ background: {c['accent_soft']}; border: 2px solid {c['accent']}; }}
QListWidget#grid::item:focus {{ border: 2px solid {c['focus']}; }}
QListWidget#grid::item:hover:!selected {{ background: {c['hover']}; }}
QListWidget#avatars::item {{ border: 1px solid transparent; }}
QListWidget#avatars::item:focus {{ border-color: {c['focus']}; }}
QListWidget#history::item {{ background: {c['card']}; border: 1px solid {c['border']}; border-radius: 12px;
                             margin: 3px 0; padding: 8px 12px; }}
QListWidget#history::item:selected {{ border: 1px solid {c['accent']}; background: {c['accent_soft']}; }}
QListWidget#history::item:hover:!selected {{ border-color: {c['border_hi']}; }}
QListWidget#history QWidget {{ background: transparent; }}

QTabWidget::pane {{ border: none; background: transparent; }}
QTabBar {{ background: transparent; }}
QTabBar::tab {{ background: transparent; padding: 7px 12px; margin-right: 4px; border: 1px solid transparent;
               border-radius: 8px; color: {c['muted']}; font-weight: 600; }}
QTabBar::tab:selected {{ background: {c['accent_soft']}; color: {c['text']}; }}
QTabBar::tab:hover:!selected {{ background: {c['hover']}; color: {c['text']}; }}
QTabBar::tab:focus {{ border-color: {c['focus']}; }}

QProgressBar {{ border: none; background: {c['raised']}; border-radius: 4px; max-height: 8px; min-height: 8px;
                color: transparent; }}
QProgressBar::chunk {{ border-radius: 4px; background: {c['accent']}; }}
QSlider::groove:horizontal {{ height: 4px; background: {c['border_hi']}; border-radius: 2px; }}
QSlider::sub-page:horizontal {{ background: {c['accent']}; border-radius: 2px; }}
QSlider::handle:horizontal {{ background: #ffffff; border: 1px solid {c['border_hi']}; width: 14px; height: 14px;
                              margin: -6px 0; border-radius: 8px; }}
QSlider::handle:horizontal:disabled {{ background: {c['faint']}; }}
QSlider::handle:horizontal:focus {{ border: 2px solid {c['focus']}; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {c['scroll']}; border-radius: 4px; min-height: 30px; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
QScrollBar:horizontal {{ height: 0; }}
QMenu {{ background: {c['card']}; border: 1px solid {c['border_hi']}; border-radius: 10px; padding: 5px; }}
QMenu::item {{ padding: 7px 18px 7px 12px; border-radius: 6px; }}
QMenu::item:selected {{ background: {c['hover']}; }}
QMenu::item:disabled {{ color: {c['faint']}; }}
QMenu::separator {{ height: 1px; background: {c['border']}; margin: 4px 6px; }}
QMessageBox {{ background: {c['card']}; }}
"""


def viewer_qss():
    c = C
    d = PALETTES["dark"]  # The preview uses a dark surround in both themes.
    return f"""
QDialog {{ background: {c['viewer']}; color: #eef1f7; }}
QDialog QWidget {{ background: transparent; color: #eef1f7; }}
QLabel {{ background: transparent; color: #eef1f7; }}
QLabel#vpath {{ color: {d['muted']}; font-size: 12px; }}
QLabel#vpill {{ border-radius: 10px; padding: 3px 10px; font-weight: 700; color: #ffffff; }}
QLabel#vcount {{ color: {d['muted']}; font-weight: 600; }}
QPushButton {{ background: rgba(255,255,255,0.08); color: #eef1f7; border: 1px solid rgba(255,255,255,0.12);
               border-radius: 10px; padding: 9px 18px; font-weight: 600; }}
QPushButton:hover {{ background: rgba(255,255,255,0.16); }}
QPushButton:disabled {{ color: {d['faint']}; background: rgba(255,255,255,0.03); }}
QPushButton#yes {{ background: {d['good_bg']}; color: {d['good_text']}; border-color: {d['good_border']}; }}
QPushButton#yes:hover {{ border-color: {d['good_text']}; }}
QPushButton#no {{ background: {d['error_bg']}; color: {d['error_text']}; border-color: {d['error_border']}; }}
QPushButton#no:hover {{ border-color: {d['error_text']}; }}
QPushButton#primary {{ background: {d['primary']}; color: #ffffff; border-color: {d['primary']}; font-weight: 700; }}
QPushButton#primary:hover {{ background: {d['primary_hover']}; }}
QPushButton:focus, QPushButton#yes:focus, QPushButton#no:focus, QPushButton#primary:focus {{ border-color: {d['focus']}; }}
QToolTip {{ background: #000000; color: #ffffff; border: none; padding: 5px 9px; }}
"""


# Backwards-compatible names (dark mode values).
QSS = qss()
VIEWER_QSS = viewer_qss()
