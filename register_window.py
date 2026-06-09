# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS

# class RegisterWindow(QMainWindow):
#     def __init__(self, db, login_window):
#         super().__init__()
#         self.db = db
#         self.login_window = login_window
#         self.setWindowTitle("Create Account")
#         self.setFixedSize(500, 650)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 500) // 2
#         y = (screen.height() - 650) // 2
#         self.setGeometry(x, y, 500, 650)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none; background: transparent;")
        
#         content = QWidget()
#         content.setStyleSheet("background-color: transparent;")
        
#         layout = QVBoxLayout(content)
#         layout.setSpacing(15)
#         layout.setContentsMargins(40, 30, 40, 30)
#         layout.setAlignment(Qt.AlignTop)
        
#         title = QLabel("CREATE ACCOUNT")
#         title.setFont(QFont("Arial", 22, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['primary']};")
#         title.setAlignment(Qt.AlignCenter)
#         layout.addWidget(title)
        
#         card = QFrame()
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
#         role_label = QLabel("Register as:")
#         role_label.setFont(QFont("Arial", 12, QFont.Bold))
#         role_label.setStyleSheet(f"color: {COLORS['primary']};")
#         card_layout.addWidget(role_label)
        
#         self.role_combo = QComboBox()
#         self.role_combo.addItems(["Job Seeker", "Employer", "Recruiter"])
#         self.role_combo.setStyleSheet("""
#             QComboBox {
#                 padding: 8px;
#                 border-radius: 8px;
#                 border: 1px solid #14213D;
#             }
#         """)
#         self.role_combo.currentTextChanged.connect(self.toggle_role_fields)
#         card_layout.addWidget(self.role_combo)
        
#         # Common Fields
#         name_label = QLabel("Full Name *")
#         name_label.setStyleSheet(f"color: {COLORS['text']};")
#         card_layout.addWidget(name_label)
#         self.name_input = QLineEdit()
#         self.name_input.setPlaceholderText("Enter your full name")
#         self.name_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.name_input)
        
#         email_label = QLabel("Email Address *")
#         email_label.setStyleSheet(f"color: {COLORS['text']};")
#         card_layout.addWidget(email_label)
#         self.email_input = QLineEdit()
#         self.email_input.setPlaceholderText("Enter your email")
#         self.email_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.email_input)
        
#         pass_label = QLabel("Password *")
#         pass_label.setStyleSheet(f"color: {COLORS['text']};")
#         card_layout.addWidget(pass_label)
#         self.pass_input = QLineEdit()
#         self.pass_input.setPlaceholderText("Choose a password")
#         self.pass_input.setEchoMode(QLineEdit.Password)
#         self.pass_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.pass_input)
        
#         confirm_label = QLabel("Confirm Password *")
#         confirm_label.setStyleSheet(f"color: {COLORS['text']};")
#         card_layout.addWidget(confirm_label)
#         self.confirm_input = QLineEdit()
#         self.confirm_input.setPlaceholderText("Confirm your password")
#         self.confirm_input.setEchoMode(QLineEdit.Password)
#         self.confirm_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.confirm_input)
        
#         # Job Seeker Fields
#         self.seeker_frame = QFrame()
#         seeker_layout = QVBoxLayout(self.seeker_frame)
        
#         fname_label = QLabel("First Name *")
#         seeker_layout.addWidget(fname_label)
#         self.fname_input = QLineEdit()
#         self.fname_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.fname_input)
        
#         lname_label = QLabel("Last Name *")
#         seeker_layout.addWidget(lname_label)
#         self.lname_input = QLineEdit()
#         self.lname_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.lname_input)
        
#         phone_label = QLabel("Phone Number")
#         seeker_layout.addWidget(phone_label)
#         self.phone_input = QLineEdit()
#         self.phone_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.phone_input)
        
#         city_label = QLabel("City")
#         seeker_layout.addWidget(city_label)
#         self.city_input = QLineEdit()
#         self.city_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.city_input)
        
#         skills_label = QLabel("Skills (comma separated) *")
#         seeker_layout.addWidget(skills_label)
#         self.skills_input = QLineEdit()
#         self.skills_input.setPlaceholderText("Python, SQL, React")
#         self.skills_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.skills_input)
        
#         exp_label = QLabel("Experience (years)")
#         seeker_layout.addWidget(exp_label)
#         self.exp_input = QComboBox()
#         self.exp_input.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
#         self.exp_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         seeker_layout.addWidget(self.exp_input)
        
#         card_layout.addWidget(self.seeker_frame)
        
#         # Employer/Recruiter Fields
#         self.employer_frame = QFrame()
#         employer_layout = QVBoxLayout(self.employer_frame)
        
#         company_label = QLabel("Company Name *")
#         employer_layout.addWidget(company_label)
#         self.company_input = QLineEdit()
#         self.company_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         employer_layout.addWidget(self.company_input)
        
#         industry_label = QLabel("Industry")
#         employer_layout.addWidget(industry_label)
#         self.industry_input = QLineEdit()
#         self.industry_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         employer_layout.addWidget(self.industry_input)
        
#         emp_location_label = QLabel("Location")
#         employer_layout.addWidget(emp_location_label)
#         self.emp_location_input = QLineEdit()
#         self.emp_location_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         employer_layout.addWidget(self.emp_location_input)
        
#         emp_phone_label = QLabel("Contact Phone")
#         employer_layout.addWidget(emp_phone_label)
#         self.emp_phone_input = QLineEdit()
#         self.emp_phone_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         employer_layout.addWidget(self.emp_phone_input)
        
#         card_layout.addWidget(self.employer_frame)
#         self.employer_frame.hide()
        
#         # Register Button
#         register_btn = QPushButton("REGISTER")
#         register_btn.setFont(QFont("Arial", 14, QFont.Bold))
#         register_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#                 padding: 12px;
#                 border-radius: 8px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
#         register_btn.clicked.connect(self.register)
#         card_layout.addWidget(register_btn)
        
#         # Back Button
#         back_btn = QPushButton("BACK TO LOGIN")
#         back_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: transparent;
#                 color: {COLORS['secondary']};
#                 padding: 10px;
#                 border: 1px solid {COLORS['secondary']};
#                 border-radius: 8px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
#         back_btn.clicked.connect(self.back)
#         card_layout.addWidget(back_btn)
        
#         layout.addWidget(card)
        
#         self.status = QLabel("")
#         self.status.setStyleSheet(f"color: {COLORS['error']};")
#         self.status.setAlignment(Qt.AlignCenter)
#         layout.addWidget(self.status)
        
#         scroll.setWidget(content)
#         main_layout = QVBoxLayout(central)
#         main_layout.addWidget(scroll)
    
#     def toggle_role_fields(self, role):
#         self.seeker_frame.hide()
#         self.employer_frame.hide()
        
#         if role == "Job Seeker":
#             self.seeker_frame.show()
#         else:
#             self.employer_frame.show()
    
#     def register(self):
#         email = self.email_input.text().strip()
#         password = self.pass_input.text()
#         confirm = self.confirm_input.text()
#         role_text = self.role_combo.currentText()
        
#         if not email or not password:
#             self.status.setText("Please fill email and password")
#             return
        
#         if password != confirm:
#             self.status.setText("Passwords do not match")
#             return
        
#         if len(password) < 6:
#             self.status.setText("Password must be at least 6 characters")
#             return
        
#         if role_text == "Job Seeker":
#             role = "seeker"
#             self.register_seeker(email, password, role)
#         elif role_text == "Employer":
#             role = "employer"
#             self.register_employer(email, password, role)
#         else:
#             role = "recruiter"
#             self.register_employer(email, password, role)
    
#     def register_seeker(self, email, password, role):
#         name = self.name_input.text().strip()
#         first_name = self.fname_input.text().strip()
#         last_name = self.lname_input.text().strip()
#         skills = self.skills_input.text().strip()
        
#         if not name or not first_name or not last_name or not skills:
#             self.status.setText("Please fill all required fields (*)")
#             return
        
#         exp_value = self.exp_input.currentText()
#         exp_years = float(exp_value) if exp_value != "10+" else 10
        
#         user_id = self.db.register_user(email, password, name, role)
        
#         if user_id:
#             self.db.create_seeker_profile(
#                 user_id, first_name, last_name,
#                 self.phone_input.text(), self.city_input.text(),
#                 skills, exp_years
#             )
#             self.status.setText("Registration successful!")
#             QTimer.singleShot(2000, self.back)
#         else:
#             self.status.setText("Email already exists")
    
#     def register_employer(self, email, password, role):
#         name = self.name_input.text().strip()
#         company_name = self.company_input.text().strip()
        
#         if not name or not company_name:
#             self.status.setText("Please fill all required fields (*)")
#             return
        
#         user_id = self.db.register_user(email, password, name, role)
        
#         if user_id:
#             self.db.create_employer_profile(
#                 user_id, company_name,
#                 self.industry_input.text(),
#                 self.emp_location_input.text(),
#                 self.emp_phone_input.text()
#             )
#             self.status.setText("Registration successful!")
#             QTimer.singleShot(2000, self.back)
#         else:
#             self.status.setText("Email already exists")
    
#     def back(self):
#         self.close()
#         self.login_window.show()
# def validate_email(self, email):
#     """Validate email format"""
#     import re
#     pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#     return re.match(pattern, email) is not None

# def register(self):
#     email = self.email_input.text().strip()
#     password = self.pass_input.text()
#     confirm = self.confirm_input.text()
#     role_text = self.role_combo.currentText()
    
#     # Validate email format
#     if not self.validate_email(email):
#         self.status.setText("Invalid email format! Example: name@domain.com")
#         return
    
#     if not email or not password:
#         self.status.setText("Please fill email and password")
#         return
    
#     if password != confirm:
#         self.status.setText("Passwords do not match")
#         return
    
#     if len(password) < 6:
#         self.status.setText("Password must be at least 6 characters")
#         return
    
#     # Rest of the registration code...




import re
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS


class RegisterWindow(QMainWindow):
    def __init__(self, db, login_window):
        super().__init__()
        self.db = db
        self.login_window = login_window
        self.setWindowTitle("Create Account – Job Portal")
        self.setMinimumSize(650, 750)
        self.resize(700, 800)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        self.center()
        self.setup_ui()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-700)//2, (sg.height()-800)//2, 700, 800)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setSpacing(14)
        layout.setContentsMargins(25, 20, 25, 20)

        # Header
        hdr = QFrame()
        hdr.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:16px;padding:14px;")
        hl = QVBoxLayout(hdr)
        ic = QLabel("📝")
        ic.setFont(QFont("Arial", 30))
        ic.setAlignment(Qt.AlignCenter)
        hl.addWidget(ic)
        t = QLabel("CREATE ACCOUNT")
        t.setFont(QFont("Arial", 18, QFont.Bold))
        t.setStyleSheet(f"color:{COLORS['accent']};")
        t.setAlignment(Qt.AlignCenter)
        hl.addWidget(t)
        layout.addWidget(hdr)

        # Main Card
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 16px;
                padding: 18px;
            }}
        """)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(12)

        # ====== REGISTER AS (Inline with other fields) ======
        reg_grid = QGridLayout()
        reg_grid.setSpacing(12)
        reg_grid.setHorizontalSpacing(20)

        reg_grid.addWidget(self._label("👤 Register as:"), 0, 0)
        self.role_combo = QComboBox()
        self.role_combo.addItems(["Job Seeker", "Employer", "Recruiter"])
        self.role_combo.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;font-size:13px;")
        self.role_combo.currentTextChanged.connect(self.toggle_role_fields)
        reg_grid.addWidget(self.role_combo, 0, 1)

        reg_grid.addWidget(self._label("Full Name *"), 0, 2)
        self.name_input = self._input("Enter your full name")
        reg_grid.addWidget(self.name_input, 0, 3)

        card_layout.addLayout(reg_grid)

        # Separator
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("background-color:#ccc;max-height:1px;margin:5px 0;")
        card_layout.addWidget(sep)

        # ====== COMMON FIELDS (2 Columns) ======
        common_grid = QGridLayout()
        common_grid.setSpacing(12)
        common_grid.setHorizontalSpacing(20)

        # Email
        common_grid.addWidget(self._label("Email Address *"), 0, 0)
        self.email_input = self._input("Enter your email")
        common_grid.addWidget(self.email_input, 0, 1)

        # Password with Show/Hide
        common_grid.addWidget(self._label("Password * (min 6 chars)"), 0, 2)
        pass_container = QWidget()
        pass_container.setStyleSheet("background:transparent;")
        pass_layout = QHBoxLayout(pass_container)
        pass_layout.setContentsMargins(0, 0, 0, 0)
        pass_layout.setSpacing(5)
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Choose a strong password")
        self.pass_input.setEchoMode(QLineEdit.Password)
        self.pass_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;font-size:13px;")
        pass_layout.addWidget(self.pass_input)
        
        self.show_pass_btn = QPushButton("👁️")
        self.show_pass_btn.setFixedSize(40, 40)
        self.show_pass_btn.setCursor(Qt.PointingHandCursor)
        self.show_pass_btn.setStyleSheet(f"background-color:{COLORS['secondary']};color:white;border-radius:10px;font-size:14px;")
        self.show_pass_btn.setCheckable(True)
        self.show_pass_btn.toggled.connect(lambda c: self.pass_input.setEchoMode(QLineEdit.Normal if c else QLineEdit.Password))
        pass_layout.addWidget(self.show_pass_btn)
        
        common_grid.addWidget(pass_container, 0, 3)

        # Confirm Password
        common_grid.addWidget(self._label("Confirm Password *"), 1, 0)
        self.confirm_input = QLineEdit()
        self.confirm_input.setPlaceholderText("Confirm your password")
        self.confirm_input.setEchoMode(QLineEdit.Password)
        self.confirm_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;font-size:13px;")
        common_grid.addWidget(self.confirm_input, 1, 1)

        # Password Strength
        self.strength_bar = QProgressBar()
        self.strength_bar.setRange(0, 4)
        self.strength_bar.setValue(0)
        self.strength_bar.setTextVisible(False)
        self.strength_bar.setFixedHeight(6)
        self.strength_bar.setStyleSheet("QProgressBar{border-radius:3px;background:#ddd;}QProgressBar::chunk{border-radius:3px;background:#FCA311;}")
        common_grid.addWidget(self.strength_bar, 1, 2, 1, 2)
        
        self.strength_lbl = QLabel("")
        self.strength_lbl.setStyleSheet("font-size:10px;color:#666;")
        common_grid.addWidget(self.strength_lbl, 2, 2, 1, 2)
        
        self.pass_input.textChanged.connect(self._update_strength)

        card_layout.addLayout(common_grid)

        # ====== JOB SEEKER DETAILS (2 Columns) ======
        self.seeker_frame = QFrame()
        self.seeker_frame.setStyleSheet(f"background-color:{COLORS['background']};border-radius:12px;padding:12px;margin-top:5px;")
        seeker_layout = QVBoxLayout(self.seeker_frame)
        
        seeker_title = QLabel("📋 JOB SEEKER DETAILS")
        seeker_title.setStyleSheet(f"color:{COLORS['primary']};font-weight:bold;font-size:13px;")
        seeker_layout.addWidget(seeker_title)
        
        seeker_grid = QGridLayout()
        seeker_grid.setSpacing(12)
        seeker_grid.setHorizontalSpacing(20)
        
        # First Name & Last Name
        seeker_grid.addWidget(self._label("First Name *"), 0, 0)
        self.fname_input = self._input("First Name")
        seeker_grid.addWidget(self.fname_input, 0, 1)
        
        seeker_grid.addWidget(self._label("Last Name *"), 0, 2)
        self.lname_input = self._input("Last Name")
        seeker_grid.addWidget(self.lname_input, 0, 3)
        
        # Phone & City
        seeker_grid.addWidget(self._label("Phone Number"), 1, 0)
        self.phone_input = self._input("+1 555-123-4567")
        seeker_grid.addWidget(self.phone_input, 1, 1)
        
        seeker_grid.addWidget(self._label("City"), 1, 2)
        self.city_input = self._input("e.g. New York")
        seeker_grid.addWidget(self.city_input, 1, 3)
        
        # Skills (full width)
        seeker_grid.addWidget(self._label("Skills * (comma-separated)"), 2, 0, 1, 4)
        self.skills_input = self._input("Python, SQL, React, JavaScript")
        seeker_grid.addWidget(self.skills_input, 3, 0, 1, 4)
        
        # Experience & Education
        seeker_grid.addWidget(self._label("Experience (years)"), 4, 0)
        self.exp_input = QComboBox()
        self.exp_input.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
        self.exp_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;")
        seeker_grid.addWidget(self.exp_input, 4, 1)
        
        seeker_grid.addWidget(self._label("Education"), 4, 2)
        self.education_input = QLineEdit()
        self.education_input.setPlaceholderText("e.g. BSc Computer Science")
        self.education_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;")
        seeker_grid.addWidget(self.education_input, 4, 3)
        
        # Certifications (full width)
        seeker_grid.addWidget(self._label("Certifications"), 5, 0, 1, 4)
        self.certifications_input = QTextEdit()
        self.certifications_input.setPlaceholderText("e.g. AWS Certified, PMP, Google Analytics")
        self.certifications_input.setMaximumHeight(60)
        self.certifications_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;")
        seeker_grid.addWidget(self.certifications_input, 6, 0, 1, 4)
        
        seeker_layout.addLayout(seeker_grid)
        card_layout.addWidget(self.seeker_frame)

        # ====== EMPLOYER / RECRUITER DETAILS (2 Columns) ======
        self.employer_frame = QFrame()
        self.employer_frame.setStyleSheet(f"background-color:{COLORS['background']};border-radius:12px;padding:12px;margin-top:5px;")
        employer_layout = QVBoxLayout(self.employer_frame)
        
        employer_title = QLabel("🏢 COMPANY DETAILS")
        employer_title.setStyleSheet(f"color:{COLORS['primary']};font-weight:bold;font-size:13px;")
        employer_layout.addWidget(employer_title)
        
        employer_grid = QGridLayout()
        employer_grid.setSpacing(12)
        employer_grid.setHorizontalSpacing(20)
        
        # Company Name & Industry
        employer_grid.addWidget(self._label("Company Name *"), 0, 0)
        self.company_input = self._input("Company Name")
        employer_grid.addWidget(self.company_input, 0, 1)
        
        employer_grid.addWidget(self._label("Industry"), 0, 2)
        self.industry_input = self._input("e.g. Information Technology")
        employer_grid.addWidget(self.industry_input, 0, 3)
        
        # Location & Phone
        employer_grid.addWidget(self._label("Location"), 1, 0)
        self.emp_location_input = self._input("City, State")
        employer_grid.addWidget(self.emp_location_input, 1, 1)
        
        employer_grid.addWidget(self._label("Contact Phone"), 1, 2)
        self.emp_phone_input = self._input("+1 555-123-4567")
        employer_grid.addWidget(self.emp_phone_input, 1, 3)
        
        # Description (full width)
        employer_grid.addWidget(self._label("Company Description"), 2, 0, 1, 4)
        self.company_desc_input = QTextEdit()
        self.company_desc_input.setPlaceholderText("Tell us about your company...")
        self.company_desc_input.setMaximumHeight(80)
        self.company_desc_input.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;")
        employer_grid.addWidget(self.company_desc_input, 3, 0, 1, 4)
        
        employer_layout.addLayout(employer_grid)
        card_layout.addWidget(self.employer_frame)
        self.employer_frame.hide()

        # Terms & Conditions
        self.terms_cb = QCheckBox("I agree to the Terms & Conditions and Privacy Policy")
        self.terms_cb.setStyleSheet("font-size:11px;color:#333;margin-top:6px;")
        card_layout.addWidget(self.terms_cb)

        # Buttons
        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)
        
        register_btn = QPushButton("✅ CREATE ACCOUNT")
        register_btn.setFont(QFont("Arial", 13, QFont.Bold))
        register_btn.setFixedHeight(46)
        register_btn.setCursor(Qt.PointingHandCursor)
        register_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
                border-radius: 12px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        register_btn.clicked.connect(self.register)
        btn_row.addWidget(register_btn)
        
        back_btn = QPushButton("← BACK TO LOGIN")
        back_btn.setFixedHeight(46)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLORS['secondary']};
                border: 2px solid {COLORS['secondary']};
                border-radius: 12px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        back_btn.clicked.connect(self.back)
        btn_row.addWidget(back_btn)
        
        card_layout.addLayout(btn_row)

        layout.addWidget(card)

        self.status = QLabel("")
        self.status.setStyleSheet(f"color:{COLORS['error']};font-size:11px;")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        layout.addStretch()

        scroll.setWidget(content)
        ml = QVBoxLayout(central)
        ml.setContentsMargins(0, 0, 0, 0)
        ml.addWidget(scroll)

    def _label(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet(f"color:{COLORS['text']};font-size:12px;font-weight:bold;")
        return lbl

    def _input(self, ph):
        w = QLineEdit()
        w.setPlaceholderText(ph)
        w.setStyleSheet("padding:10px;border-radius:10px;border:1.5px solid #14213D;background:white;font-size:13px;")
        w.setMinimumHeight(40)
        return w

    def toggle_role_fields(self, role):
        self.seeker_frame.setVisible(role == "Job Seeker")
        self.employer_frame.setVisible(role in ("Employer", "Recruiter"))

    def _update_strength(self, text):
        score = 0
        if len(text) >= 6:
            score += 1
        if len(text) >= 10:
            score += 1
        if re.search(r'[A-Z]', text):
            score += 1
        if re.search(r'[0-9!@#$%^&*]', text):
            score += 1
        self.strength_bar.setValue(score)
        labels = ["", "Weak", "Fair", "Good", "Strong"]
        colors = ["", "#C62828", "#FCA311", "#0077B6", "#2E7D32"]
        if text:
            self.strength_lbl.setText(f"Strength: {labels[score]}")
            self.strength_lbl.setStyleSheet(f"font-size:10px;color:{colors[score]};")
            self.strength_bar.setStyleSheet(
                f"QProgressBar{{border-radius:3px;background:#ddd;}}"
                f"QProgressBar::chunk{{border-radius:3px;background:{colors[score]};}}"
            )
        else:
            self.strength_lbl.setText("")

    def validate_email(self, email):
        return bool(re.match(r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$', email))

    def register(self):
        email = self.email_input.text().strip()
        password = self.pass_input.text()
        confirm = self.confirm_input.text()
        role_txt = self.role_combo.currentText()

        if not self.name_input.text().strip():
            self.status.setText("⚠ Full name is required.")
            return
        if not email:
            self.status.setText("⚠ Email is required.")
            return
        if not self.validate_email(email):
            self.status.setText("⚠ Please enter a valid email address.")
            return
        if not password:
            self.status.setText("⚠ Password is required.")
            return
        if len(password) < 6:
            self.status.setText("⚠ Password must be at least 6 characters.")
            return
        if password != confirm:
            self.status.setText("⚠ Passwords do not match.")
            return
        if not self.terms_cb.isChecked():
            self.status.setText("⚠ Please accept the Terms & Conditions.")
            return

        if role_txt == "Job Seeker":
            self._register_seeker(email, password)
        else:
            self._register_employer(email, password, "employer" if role_txt == "Employer" else "recruiter")

    def _register_seeker(self, email, password):
        name = self.name_input.text().strip()
        first = self.fname_input.text().strip()
        last = self.lname_input.text().strip()
        skills = self.skills_input.text().strip()

        if not first or not last or not skills:
            self.status.setText("⚠ First name, last name and skills are required.")
            return

        exp_val = self.exp_input.currentText()
        exp_yrs = float(exp_val) if exp_val != "10+" else 10.0

        user_id = self.db.register_user(email, password, name, "seeker")
        if user_id:
            self.db.create_seeker_profile(
                user_id, first, last,
                self.phone_input.text(), self.city_input.text(),
                skills, exp_yrs,
                self.education_input.text(),
                self.certifications_input.toPlainText()
            )
            self.status.setStyleSheet(f"color:{COLORS['success']};font-size:12px;")
            self.status.setText("✅ Registration successful! Redirecting to login...")
            QTimer.singleShot(1800, self.back)
        else:
            self.status.setText("⚠ This email is already registered.")

    def _register_employer(self, email, password, role):
        name = self.name_input.text().strip()
        company = self.company_input.text().strip()

        if not name or not company:
            self.status.setText("⚠ Full name and company name are required.")
            return

        user_id = self.db.register_user(email, password, name, role)
        if user_id:
            self.db.create_employer_profile(
                user_id, company,
                self.industry_input.text(),
                self.emp_location_input.text(),
                self.emp_phone_input.text(),
                description=self.company_desc_input.toPlainText()
            )
            self.status.setStyleSheet(f"color:{COLORS['success']};font-size:12px;")
            self.status.setText("✅ Registration successful! Redirecting to login...")
            QTimer.singleShot(1800, self.back)
        else:
            self.status.setText("⚠ This email is already registered.")

    def back(self):
        self.close()
        self.login_window.show_login()