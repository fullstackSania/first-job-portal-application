# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'sania123',
    'database': 'jobportal_system',
    'charset': 'utf8mb4',
    'cursorclass': 'pymysql.cursors.DictCursor'
}

# Color Palette - Black/Gold/Navy Theme
COLORS = {
    'primary': '#000000',
    'secondary': '#14213D',
    'accent': '#FCA311',
    'card': '#E5E5E5',
    'background': '#FFFFFF',
    'text': '#000000',
    'white': '#FFFFFF',
    'success': '#2E7D32',
    'error': '#C62828',
    'warning': '#FCA311'
}

# Button Style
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

# Input Style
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

# Card Style
CARD_STYLE = f"""
    QFrame {{
        background-color: {COLORS['card']};
        border-radius: 15px;
        padding: 20px;
        border: 1px solid {COLORS['secondary']};
    }}
"""