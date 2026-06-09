
# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from database import Database
# from db_config import COLORS

# class LoginWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.db = Database()
#         self.setWindowTitle("Job Portal - Login")
#         # Set minimum size, not fixed size - allows maximize
#         self.setMinimumSize(400, 600)
#         self.resize(450, 600)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 450) // 2
#         y = (screen.height() - 600) // 2
#         self.setGeometry(x, y, 450, 600)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         # Main layout
#         main_layout = QVBoxLayout(central)
#         main_layout.setAlignment(Qt.AlignCenter)
#         main_layout.setSpacing(20)
#         main_layout.setContentsMargins(30, 30, 30, 30)
        
#         # Scroll area to handle content when window is small
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none; background: transparent;")
#         scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
#         scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
#         # Content widget that will scroll
#         content_widget = QWidget()
#         content_layout = QVBoxLayout(content_widget)
#         content_layout.setAlignment(Qt.AlignCenter)
#         content_layout.setSpacing(20)
#         content_layout.setContentsMargins(20, 20, 20, 20)
        
#         # Logo/Title
#         title = QLabel("JOB PORTAL")
#         title.setFont(QFont("Arial", 28, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['primary']};")
#         title.setAlignment(Qt.AlignCenter)
#         content_layout.addWidget(title)
        
#         subtitle = QLabel("Find Your Dream Job")
#         subtitle.setFont(QFont("Arial", 12))
#         subtitle.setStyleSheet(f"color: {COLORS['secondary']};")
#         subtitle.setAlignment(Qt.AlignCenter)
#         content_layout.addWidget(subtitle)
        
#         content_layout.addSpacing(20)
        
#         # Login Card - No fixed width, uses layout
#         card = QFrame()
#         card.setMinimumWidth(320)
#         card.setMaximumWidth(400)
#         card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 20px;
#             }}
#         """)
#         card_layout = QVBoxLayout(card)
#         card_layout.setSpacing(12)
        
#         # Role Selection
#         role_label = QLabel("Login as:")
#         role_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; font-weight: bold;")
#         card_layout.addWidget(role_label)
        
#         self.role_combo = QComboBox()
#         self.role_combo.addItems(["Job Seeker", "Employer", "Recruiter", "Admin"])
#         self.role_combo.setFixedHeight(40)
#         self.role_combo.setStyleSheet("""
#             QComboBox {
#                 padding: 8px 15px;
#                 border-radius: 8px;
#                 border: 1px solid #14213D;
#                 background-color: white;
#                 color: black;
#             }
#         """)
#         card_layout.addWidget(self.role_combo)
        
#         # Email
#         email_label = QLabel("Email Address")
#         email_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px;")
#         card_layout.addWidget(email_label)
        
#         self.email_input = QLineEdit()
#         self.email_input.setPlaceholderText("Enter your email")
#         self.email_input.setFixedHeight(40)
#         self.email_input.setStyleSheet("""
#             QLineEdit {
#                 padding: 8px 15px;
#                 border-radius: 8px;
#                 border: 1px solid #14213D;
#                 background-color: white;
#                 color: black;
#             }
#         """)
#         card_layout.addWidget(self.email_input)
        
#         # Password
#         pass_label = QLabel("Password")
#         pass_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px;")
#         card_layout.addWidget(pass_label)
        
#         self.pass_input = QLineEdit()
#         self.pass_input.setPlaceholderText("Enter your password")
#         self.pass_input.setEchoMode(QLineEdit.Password)
#         self.pass_input.setFixedHeight(40)
#         self.pass_input.setStyleSheet("""
#             QLineEdit {
#                 padding: 8px 15px;
#                 border-radius: 8px;
#                 border: 1px solid #14213D;
#                 background-color: white;
#                 color: black;
#             }
#         """)
#         card_layout.addWidget(self.pass_input)
        
#         # Show Password
#         self.show_password = QCheckBox("Show Password")
#         self.show_password.setStyleSheet(f"color: {COLORS['text']};")
#         self.show_password.toggled.connect(self.toggle_password)
#         card_layout.addWidget(self.show_password)
        
#         # Login Button
#         login_btn = QPushButton("LOGIN")
#         login_btn.setFont(QFont("Arial", 14, QFont.Bold))
#         login_btn.setFixedHeight(45)
#         login_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#                 border-radius: 8px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
#         login_btn.clicked.connect(self.login)
#         card_layout.addWidget(login_btn)
        
#         # Register Button
#         register_btn = QPushButton("CREATE NEW ACCOUNT")
#         register_btn.setFixedHeight(40)
#         register_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: transparent;
#                 color: {COLORS['secondary']};
#                 border: 1px solid {COLORS['secondary']};
#                 border-radius: 8px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
#         register_btn.clicked.connect(self.open_register)
#         card_layout.addWidget(register_btn)
        
#         content_layout.addWidget(card, 0, Qt.AlignCenter)
        
#         # Status
#         self.status = QLabel("")
#         self.status.setStyleSheet(f"color: {COLORS['error']};")
#         self.status.setAlignment(Qt.AlignCenter)
#         self.status.setWordWrap(True)
#         content_layout.addWidget(self.status)
        
#         # Add stretch to push content to top when window is tall
#         content_layout.addStretch()
        
#         scroll.setWidget(content_widget)
#         main_layout.addWidget(scroll)
    
#     def toggle_password(self):
#         if self.show_password.isChecked():
#             self.pass_input.setEchoMode(QLineEdit.Normal)
#         else:
#             self.pass_input.setEchoMode(QLineEdit.Password)
    
#     def login(self):
#         email = self.email_input.text().strip()
#         password = self.pass_input.text()
#         selected_role_text = self.role_combo.currentText()
        
#         # Convert display role to database role
#         role_mapping = {
#             "Job Seeker": "seeker",
#             "Employer": "employer",
#             "Recruiter": "recruiter",
#             "Admin": "admin"
#         }
#         selected_role = role_mapping.get(selected_role_text, "seeker")
        
#         if not email or not password:
#             self.status.setText("Please enter email and password")
#             return
        
#         user = self.db.login(email, password)
        
#         if user:
#             # Check role matches selected role
#             if user['role'] != selected_role:
#                 self.status.setText(f"This account is not a {selected_role_text}")
#                 return
            
#             self.status.setText("Login successful!")
#             self.hide()
            
#             # Open the appropriate dashboard based on role
#             if user['role'] == 'admin':
#                 from admin_dashboard import AdminDashboard
#                 self.dashboard = AdminDashboard(self.db, user['user_id'])
#             elif user['role'] == 'employer':
#                 from employer_dashboard import EmployerDashboard
#                 self.dashboard = EmployerDashboard(self.db, user['user_id'])
#             elif user['role'] == 'recruiter':
#                 from recruiter_dashboard import RecruiterDashboard
#                 self.dashboard = RecruiterDashboard(self.db, user['user_id'])
#             elif user['role'] == 'seeker':
#                 from seeker_dashboard import SeekerDashboard
#                 self.dashboard = SeekerDashboard(self.db, user['user_id'])
#             else:
#                 self.status.setText("Unknown role. Please contact support.")
#                 return
                
#             self.dashboard.show()
#         else:
#             self.status.setText("Invalid email or password")
    
#     def open_register(self):
#         from register_window import RegisterWindow
#         self.register_win = RegisterWindow(self.db, self)
#         self.register_win.show()
#         self.hide()




from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from database import Database
from db_config import COLORS
import re


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.dashboard = None
        self.setWindowTitle("Job Portal - Secure Login")
        self.setMinimumSize(450, 520)  # Minimum size, can be larger
        self.resize(500, 560)  # Default size
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        # Allow maximize
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | 
                           Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        
        self.center()
        self.setup_ui()

    def center(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 500) // 2
        y = (screen.height() - 560) // 2
        self.setGeometry(x, y, 500, 560)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        # Main layout with center alignment
        main_layout = QVBoxLayout(central)
        main_layout.setAlignment(Qt.AlignCenter)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(30, 20, 30, 20)

        # Header - Compact
        hdr = QFrame()
        hdr.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {COLORS['primary']}, stop:1 {COLORS['secondary']});
                border-radius: 14px;
                padding: 10px;
            }}
        """)
        hdr.setMaximumWidth(400)
        hl = QVBoxLayout(hdr)
        hl.setSpacing(3)
        
        portal_icon = QLabel("💼")
        portal_icon.setFont(QFont("Arial", 30))
        portal_icon.setAlignment(Qt.AlignCenter)
        hl.addWidget(portal_icon)
        
        portal_title = QLabel("JOB PORTAL")
        portal_title.setFont(QFont("Arial", 20, QFont.Bold))
        portal_title.setStyleSheet(f"color: {COLORS['accent']};")
        portal_title.setAlignment(Qt.AlignCenter)
        hl.addWidget(portal_title)
        
        portal_sub = QLabel("Secure Login · Smart Recruitment")
        portal_sub.setFont(QFont("Arial", 9))
        portal_sub.setStyleSheet("color: #cccccc;")
        portal_sub.setAlignment(Qt.AlignCenter)
        hl.addWidget(portal_sub)
        
        main_layout.addWidget(hdr, 0, Qt.AlignCenter)

        # Login Card - Compact
        card = QFrame()
        card.setMaximumWidth(420)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 14px;
                padding: 20px;
                border: 1px solid #e0e0e0;
            }}
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(12)

        welcome = QLabel("Welcome Back!")
        welcome.setFont(QFont("Arial", 14, QFont.Bold))
        welcome.setStyleSheet(f"color: {COLORS['primary']};")
        welcome.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(welcome)

        # Role Selection - Compact Row
        role_row = QHBoxLayout()
        role_row.setSpacing(10)
        role_label = QLabel("Account Type:")
        role_label.setStyleSheet(f"color:{COLORS['text']};font-size:12px;font-weight:bold;")
        role_row.addWidget(role_label)
        
        self.role_combo = QComboBox()
        self.role_combo.addItems(["👤 Job Seeker", "🏢 Employer", "🎯 Recruiter", "👑 Admin"])
        self.role_combo.setFixedHeight(36)
        self.role_combo.setStyleSheet(f"""
            QComboBox {{
                padding: 6px 12px;
                border-radius: 8px;
                border: 1.5px solid {COLORS['secondary']};
                background-color: white;
                font-size: 12px;
            }}
        """)
        role_row.addWidget(self.role_combo)
        role_row.addStretch()
        card_layout.addLayout(role_row)

        # Email Field
        email_label = QLabel("Email Address")
        email_label.setStyleSheet(f"color:{COLORS['text']};font-size:12px;")
        card_layout.addWidget(email_label)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter your registered email")
        self.email_input.setFixedHeight(38)
        self.email_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 8px 12px;
                border-radius: 8px;
                border: 1.5px solid {COLORS['secondary']};
                background-color: white;
                font-size: 12px;
            }}
            QLineEdit:focus {{
                border: 1.5px solid {COLORS['accent']};
            }}
        """)
        card_layout.addWidget(self.email_input)

        # Password Field with Show/Hide
        pass_label = QLabel("Password")
        pass_label.setStyleSheet(f"color:{COLORS['text']};font-size:12px;")
        card_layout.addWidget(pass_label)
        
        pass_container = QWidget()
        pass_layout = QHBoxLayout(pass_container)
        pass_layout.setContentsMargins(0, 0, 0, 0)
        pass_layout.setSpacing(5)
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Enter your password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setFixedHeight(38)
        self.pass_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 8px 12px;
                border-radius: 8px;
                border: 1.5px solid {COLORS['secondary']};
                background-color: white;
                font-size: 12px;
            }}
        """)
        self.pass_input.returnPressed.connect(self.login)
        pass_layout.addWidget(self.pass_input)
        
        self.show_pass_btn = QPushButton("👁️")
        self.show_pass_btn.setFixedSize(38, 38)
        self.show_pass_btn.setCursor(Qt.PointingHandCursor)
        self.show_pass_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['secondary']};
                color: white;
                border-radius: 8px;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        self.show_pass_btn.setCheckable(True)
        self.show_pass_btn.toggled.connect(self.toggle_password)
        pass_layout.addWidget(self.show_pass_btn)
        
        card_layout.addWidget(pass_container)

        # Login Button
        login_btn = QPushButton("🔐 LOGIN")
        login_btn.setFont(QFont("Arial", 13, QFont.Bold))
        login_btn.setFixedHeight(44)
        login_btn.setCursor(Qt.PointingHandCursor)
        login_btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {COLORS['accent']}, stop:1 {COLORS['secondary']});
                color: {COLORS['primary']};
                border-radius: 10px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {COLORS['secondary']}, stop:1 {COLORS['primary']});
                color: white;
            }}
        """)
        login_btn.clicked.connect(self.login)
        card_layout.addWidget(login_btn)

        # Divider
        divider_layout = QHBoxLayout()
        left_line = QFrame()
        left_line.setFrameShape(QFrame.HLine)
        left_line.setStyleSheet("background-color:#cccccc;max-height:1px;")
        right_line = QFrame()
        right_line.setFrameShape(QFrame.HLine)
        right_line.setStyleSheet("background-color:#cccccc;max-height:1px;")
        divider_label = QLabel("New here?")
        divider_label.setStyleSheet("color:#888888;font-size:11px;padding:0 8px;")
        divider_layout.addWidget(left_line)
        divider_layout.addWidget(divider_label)
        divider_layout.addWidget(right_line)
        card_layout.addLayout(divider_layout)

        # Register Button
        register_btn = QPushButton("CREATE NEW ACCOUNT")
        register_btn.setFixedHeight(40)
        register_btn.setCursor(Qt.PointingHandCursor)
        register_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLORS['secondary']};
                border: 1.5px solid {COLORS['secondary']};
                border-radius: 10px;
                font-size: 12px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        register_btn.clicked.connect(self.open_register)
        card_layout.addWidget(register_btn)

        main_layout.addWidget(card, 0, Qt.AlignCenter)

        # Status Label
        self.status = QLabel("")
        self.status.setStyleSheet(f"color: {COLORS['error']}; font-size: 11px;")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setWordWrap(True)
        main_layout.addWidget(self.status)

    def toggle_password(self, checked):
        if checked:
            self.pass_input.setEchoMode(QLineEdit.Normal)
            self.show_pass_btn.setText("🙈")
        else:
            self.pass_input.setEchoMode(QLineEdit.Password)
            self.show_pass_btn.setText("👁️")

    def validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def _open_dashboard(self, user):
        role = user['role']
        uid = user['user_id']

        if self.dashboard:
            try:
                self.dashboard.close()
            except Exception:
                pass

        if role == 'admin':
            from admin_dashboard import AdminDashboard
            self.dashboard = AdminDashboard(self.db, uid)
        elif role == 'employer':
            from employer_dashboard import EmployerDashboard
            self.dashboard = EmployerDashboard(self.db, uid)
        elif role == 'recruiter':
            from recruiter_dashboard import RecruiterDashboard
            self.dashboard = RecruiterDashboard(self.db, uid)
        elif role == 'seeker':
            from seeker_dashboard import SeekerDashboard
            self.dashboard = SeekerDashboard(self.db, uid)
        else:
            self.status.setText("Unknown role – contact support.")
            self.show()
            return

        self.dashboard.setAttribute(Qt.WA_DeleteOnClose, False)
        self.dashboard.destroyed.connect(self.show)
        self.hide()
        self.dashboard.show()

    def login(self):
        email = self.email_input.text().strip()
        password = self.pass_input.text()

        role_map = {
            "👤 Job Seeker": "seeker",
            "🏢 Employer": "employer",
            "🎯 Recruiter": "recruiter",
            "👑 Admin": "admin",
        }
        selected_role = role_map[self.role_combo.currentText()]
        selected_role_txt = self.role_combo.currentText().replace("👤 ", "").replace("🏢 ", "").replace("🎯 ", "").replace("👑 ", "")

        if not email or not password:
            self.status.setText("⚠ Please enter email and password.")
            return

        if not self.validate_email(email):
            self.status.setText("⚠ Please enter a valid email address.")
            return

        if "'" in email or '"' in email or "--" in email:
            self.status.setText("⚠ Invalid email format.")
            return

        user = self.db.login(email, password)

        if user:
            if user['role'] != selected_role:
                self.status.setText(f"⚠ This account is registered as '{user['role']}', not '{selected_role_txt}'.")
                return
            self.status.setText("✅ Login successful! Redirecting...")
            QTimer.singleShot(500, lambda: self._open_dashboard(user))
        else:
            self.status.setText("⚠ Invalid email or password.")

    def open_register(self):
        from register_window import RegisterWindow
        self.register_win = RegisterWindow(self.db, self)
        self.register_win.show()
        self.hide()

    def show_login(self):
        self.email_input.clear()
        self.pass_input.clear()
        self.status.setText("")
        self.show()