# # Color Palette - Ocean Blue Theme

# COLORS = {
#     'primary': '#03045E',
#     'secondary': '#0077B6',
#     'accent': '#00B4D8',
#     'card': '#90E0EF',
#     'background': '#CAF0F8',
#     'text': '#03045E',
#     'white': '#FFFFFF',
#     'success': '#2E7D32',
#     'error': '#C62828',
#     'warning': '#F59E0B',
#     'info': '#0077B6'
# }

# def get_style(widget_type):
#     styles = {
#         'button': f"""
#             QPushButton {{
#                 background-color: {COLORS['primary']};
#                 color: {COLORS['background']};
#                 padding: 10px 20px;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 font-size: 14px;
#                 min-width: 120px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#             }}
#         """,
#         'secondary_button': f"""
#             QPushButton {{
#                 background-color: {COLORS['secondary']};
#                 color: {COLORS['white']};
#                 padding: 10px 20px;
#                 border-radius: 8px;
#                 font-size: 14px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['accent']};
#             }}
#         """,
#         'input': f"""
#             QLineEdit, QTextEdit, QComboBox, QDateEdit {{
#                 padding: 10px;
#                 border-radius: 8px;
#                 background-color: {COLORS['white']};
#                 border: 1px solid {COLORS['secondary']};
#                 color: {COLORS['text']};
#                 font-size: 14px;
#                 min-width: 250px;
#             }}
#             QLineEdit:focus, QTextEdit:focus {{
#                 border: 2px solid {COLORS['primary']};
#             }}
#         """,
#         'card': f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 25px;
#                 border: 1px solid {COLORS['secondary']};
#             }}
#         """,
#         'header': f"""
#             QFrame {{
#                 background-color: {COLORS['primary']};
#                 border-bottom: 2px solid {COLORS['accent']};
#                 padding: 15px;
#                 min-height: 70px;
#             }}
#         """,
#         'tab': f"""
#             QTabWidget::pane {{
#                 background-color: {COLORS['background']};
#                 border: none;
#             }}
#             QTabBar::tab {{
#                 background-color: {COLORS['card']};
#                 color: {COLORS['text']};
#                 padding: 10px 25px;
#                 margin: 5px;
#                 border-radius: 10px;
#                 font-size: 13px;
#                 font-weight: bold;
#             }}
#             QTabBar::tab:selected {{
#                 background-color: {COLORS['primary']};
#                 color: {COLORS['background']};
#             }}
#             QTabBar::tab:hover {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#             }}
#         """,
#         'list': f"""
#             QListWidget {{
#                 background-color: transparent;
#                 border: none;
#                 padding: 10px;
#             }}
#             QListWidget::item {{
#                 background-color: {COLORS['card']};
#                 margin: 5px;
#                 padding: 12px;
#                 border-radius: 10px;
#                 border: 1px solid {COLORS['secondary']};
#                 color: {COLORS['text']};
#             }}
#             QListWidget::item:selected {{
#                 background-color: {COLORS['primary']};
#                 color: {COLORS['background']};
#             }}
#         """
#     }
#     return styles.get(widget_type, "")

COLORS = {
    'primary': '#000000',
    'secondary': '#14213D',
    'accent': '#FCA311',
    'card': '#E5E5E5',
    'background': '#FFFFFF',
    'text': '#000000',
    'text_light': '#14213D',
    'white': '#FFFFFF',
    'success': '#2E7D32',
    'error': '#C62828',
    'warning': '#FCA311',
    'info': '#14213D'
}

# Button Styles
BUTTON_STYLE = f"""
    QPushButton {{
        background-color: {COLORS['primary']};
        color: {COLORS['white']};
        padding: 10px 20px;
        border-radius: 8px;
        font-weight: bold;
        font-size: 14px;
    }}
    QPushButton:hover {{
        background-color: {COLORS['accent']};
        color: {COLORS['primary']};
    }}
"""

SECONDARY_BUTTON_STYLE = f"""
    QPushButton {{
        background-color: {COLORS['secondary']};
        color: {COLORS['white']};
        padding: 10px 20px;
        border-radius: 8px;
        font-weight: bold;
        font-size: 14px;
    }}
    QPushButton:hover {{
        background-color: {COLORS['accent']};
        color: {COLORS['primary']};
    }}
"""

CARD_STYLE = f"""
    QFrame {{
        background-color: {COLORS['card']};
        border-radius: 15px;
        padding: 20px;
        border: 1px solid {COLORS['secondary']};
    }}
"""

INPUT_STYLE = f"""
    QLineEdit, QTextEdit, QComboBox {{
        padding: 10px;
        border-radius: 8px;
        border: 1px solid {COLORS['secondary']};
        background-color: {COLORS['white']};
        color: {COLORS['text']};
    }}
    QLineEdit:focus, QTextEdit:focus {{
        border: 2px solid {COLORS['accent']};
    }}
"""

def get_style(widget_type):
    styles = {
        'button': BUTTON_STYLE,
        'secondary_button': SECONDARY_BUTTON_STYLE,
        'card': CARD_STYLE,
        'input': INPUT_STYLE
    }
    return styles.get(widget_type, "")