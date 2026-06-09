from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS

class RatingsWindow(QMainWindow):
    def __init__(self, db, user_id, role, application_id=None):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.role = role
        self.application_id = application_id
        self.setWindowTitle("Rate Your Experience")
        self.setFixedSize(500, 500)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        self.center()
        self.setup_ui()
    
    def center(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 500) // 2
        y = (screen.height() - 500) // 2
        self.setGeometry(x, y, 500, 500)
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel("⭐ Rate Your Experience")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Stars
        self.rating_group = QButtonGroup()
        rating_layout = QHBoxLayout()
        self.star_buttons = []
        
        for i in range(1, 6):
            btn = QPushButton("☆")
            btn.setFixedSize(60, 60)
            btn.setFont(QFont("Arial", 24))
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['background']};
                    border: 2px solid {COLORS['secondary']};
                    border-radius: 30px;
                }}
                QPushButton:checked {{
                    background-color: {COLORS['accent']};
                    color: {COLORS['primary']};
                }}
            """)
            btn.setCheckable(True)
            self.rating_group.addButton(btn, i)
            rating_layout.addWidget(btn)
            self.star_buttons.append(btn)
        
        rating_layout.addStretch()
        main_layout.addLayout(rating_layout)
        
        # Review
        review_label = QLabel("Your Review:")
        review_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 14px;")
        main_layout.addWidget(review_label)
        
        self.review_input = QTextEdit()
        self.review_input.setPlaceholderText("Share your experience...")
        self.review_input.setMaximumHeight(120)
        self.review_input.setStyleSheet("background-color: white; border-radius: 8px; padding: 10px; border: 1px solid #14213D;")
        main_layout.addWidget(self.review_input)
        
        submit_btn = QPushButton("SUBMIT RATING")
        submit_btn.setFont(QFont("Arial", 14, QFont.Bold))
        submit_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
                padding: 15px;
                border-radius: 8px;
            }}
        """)
        submit_btn.clicked.connect(self.submit_rating)
        main_layout.addWidget(submit_btn)
    
    def submit_rating(self):
        selected = self.rating_group.checkedButton()
        if not selected:
            QMessageBox.warning(self, "Error", "Please select a rating")
            return
        
        rating_value = self.rating_group.id(selected)
        review_text = self.review_input.toPlainText()
        
        if not review_text:
            QMessageBox.warning(self, "Error", "Please write a review")
            return
        
        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT e.user_id as employer_user_id
            FROM applications a
            JOIN jobs j ON a.job_id = j.job_id
            JOIN employers e ON j.employer_id = e.employer_id
            WHERE a.application_id = %s
        """, (self.application_id,))
        result = cursor.fetchone()
        cursor.close()
        
        if result:
            success = self.db.add_rating(
                self.user_id, result['employer_user_id'], 
                rating_value, review_text, 'seeker_to_employer', self.application_id
            )
            if success:
                QMessageBox.information(self, "Success", "Thank you for your feedback!")
                self.close()
            else:
                QMessageBox.warning(self, "Error", "Failed to submit rating")
        else:
            QMessageBox.warning(self, "Error", "Could not find employer")