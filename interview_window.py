# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from datetime import datetime

# class InterviewWindow(QMainWindow):
#     def __init__(self, db, user_id, role):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.role = role  # 'employer' or 'seeker'
#         self.current_interview_id = None
#         self.setWindowTitle("Interview Management")
#         self.setMinimumSize(900, 650)
#         self.resize(950, 700)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_interviews()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 950) // 2
#         y = (screen.height() - 700) // 2
#         self.setGeometry(x, y, 950, 700)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
#         main_layout = QVBoxLayout(central)
#         main_layout.setSpacing(15)
#         main_layout.setContentsMargins(20, 20, 20, 20)
        
#         # Header
#         header = QFrame()
#         header.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['primary']};
#                 border-radius: 15px;
#             }}
#         """)
#         header.setFixedHeight(60)
#         header_layout = QHBoxLayout(header)
        
#         title = QLabel("📅 INTERVIEW MANAGEMENT")
#         title.setFont(QFont("Arial", 18, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         close_btn = QPushButton("CLOSE")
#         close_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 6px 20px;
#                 border-radius: 8px;
#                 font-weight: bold;
#             }}
#         """)
#         close_btn.clicked.connect(self.close)
#         header_layout.addWidget(close_btn)
        
#         main_layout.addWidget(header)
        
#         # Stats Cards
#         stats_frame = QFrame()
#         stats_layout = QHBoxLayout(stats_frame)
#         stats_layout.setSpacing(15)
        
#         self.scheduled_card = self.create_stat_card("📅 Scheduled", "0")
#         stats_layout.addWidget(self.scheduled_card)
        
#         self.completed_card = self.create_stat_card("✅ Completed", "0")
#         stats_layout.addWidget(self.completed_card)
        
#         self.cancelled_card = self.create_stat_card("❌ Cancelled", "0")
#         stats_layout.addWidget(self.cancelled_card)
        
#         main_layout.addWidget(stats_frame)
        
#         # Main content area - Split view
#         content_split = QSplitter(Qt.Horizontal)
        
#         # Left Panel - Interviews List
#         left_panel = QFrame()
#         left_panel.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#             }}
#         """)
#         left_layout = QVBoxLayout(left_panel)
#         left_layout.setSpacing(10)
#         left_layout.setContentsMargins(10, 10, 10, 10)
        
#         list_label = QLabel("📋 INTERVIEWS")
#         list_label.setFont(QFont("Arial", 14, QFont.Bold))
#         list_label.setStyleSheet(f"color: {COLORS['primary']};")
#         left_layout.addWidget(list_label)
        
#         self.interviews_list = QListWidget()
#         self.interviews_list.setStyleSheet(f"""
#             QListWidget {{
#                 background-color: white;
#                 border-radius: 8px;
#                 padding: 8px;
#             }}
#             QListWidget::item {{
#                 background-color: white;
#                 margin: 5px;
#                 padding: 12px;
#                 border-radius: 8px;
#                 border: 1px solid #ddd;
#             }}
#             QListWidget::item:selected {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#             }}
#         """)
#         self.interviews_list.itemClicked.connect(self.on_interview_selected)
#         left_layout.addWidget(self.interviews_list)
        
#         content_split.addWidget(left_panel)
        
#         # Right Panel - Interview Details
#         right_panel = QFrame()
#         right_panel.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#             }}
#         """)
#         right_layout = QVBoxLayout(right_panel)
#         right_layout.setSpacing(10)
#         right_layout.setContentsMargins(15, 15, 15, 15)
        
#         details_title = QLabel("📌 INTERVIEW DETAILS")
#         details_title.setFont(QFont("Arial", 14, QFont.Bold))
#         details_title.setStyleSheet(f"color: {COLORS['primary']};")
#         right_layout.addWidget(details_title)
        
#         # Details in a nicely formatted group box - FIXED
#         details_group = QGroupBox()
#         details_group.setStyleSheet("""
#             QGroupBox {
#                 background-color: white;
#                 border-radius: 10px;
#                 margin-top: 5px;
#                 padding-top: 15px;
#             }
#         """)
#         details_group_layout = QVBoxLayout(details_group)
#         details_group_layout.setSpacing(8)
        
#         self.details_label = QLabel()
#         self.details_label.setWordWrap(True)
#         self.details_label.setTextFormat(Qt.RichText)
#         self.details_label.setStyleSheet("""
#             QLabel {
#                 padding: 15px;
#                 font-size: 13px;
#                 line-height: 1.6;
#             }
#         """)
#         details_group_layout.addWidget(self.details_label)
        
#         right_layout.addWidget(details_group)
        
#         # For employer - feedback section
#         if self.role == 'employer':
#             # Separator
#             line = QFrame()
#             line.setFrameShape(QFrame.HLine)
#             line.setStyleSheet("background-color: #ddd; max-height: 1px; margin: 5px 0;")
#             right_layout.addWidget(line)
            
#             # Feedback section
#             feedback_label = QLabel("📝 INTERVIEW FEEDBACK")
#             feedback_label.setFont(QFont("Arial", 12, QFont.Bold))
#             feedback_label.setStyleSheet(f"color: {COLORS['primary']};")
#             right_layout.addWidget(feedback_label)
            
#             self.feedback_input = QTextEdit()
#             self.feedback_input.setPlaceholderText("Enter feedback about the candidate...")
#             self.feedback_input.setMaximumHeight(100)
#             self.feedback_input.setStyleSheet("""
#                 QTextEdit {
#                     background-color: white;
#                     border-radius: 8px;
#                     padding: 8px;
#                     border: 1px solid #ddd;
#                 }
#             """)
#             right_layout.addWidget(self.feedback_input)
            
#             # Result selection
#             result_layout = QHBoxLayout()
#             result_layout.addWidget(QLabel("Result:"))
#             self.result_combo = QComboBox()
#             self.result_combo.addItems(["Pending", "Selected", "Rejected", "On Hold"])
#             self.result_combo.setStyleSheet("""
#                 QComboBox {
#                     padding: 6px;
#                     border-radius: 6px;
#                     border: 1px solid #ddd;
#                 }
#             """)
#             result_layout.addWidget(self.result_combo)
#             result_layout.addStretch()
#             right_layout.addLayout(result_layout)
            
#             # Buttons
#             btn_layout = QHBoxLayout()
#             btn_layout.setSpacing(10)
            
#             complete_btn = QPushButton("✓ Mark as Completed")
#             complete_btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['success']};
#                     color: white;
#                     padding: 8px;
#                     border-radius: 6px;
#                     font-weight: bold;
#                 }}
#             """)
#             complete_btn.clicked.connect(self.mark_completed)
#             btn_layout.addWidget(complete_btn)
            
#             cancel_btn = QPushButton("✗ Cancel Interview")
#             cancel_btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['error']};
#                     color: white;
#                     padding: 8px;
#                     border-radius: 6px;
#                     font-weight: bold;
#                 }}
#             """)
#             cancel_btn.clicked.connect(self.cancel_interview)
#             btn_layout.addWidget(cancel_btn)
            
#             submit_btn = QPushButton("Submit Feedback")
#             submit_btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['accent']};
#                     color: {COLORS['primary']};
#                     padding: 8px;
#                     border-radius: 6px;
#                     font-weight: bold;
#                 }}
#             """)
#             submit_btn.clicked.connect(self.submit_feedback)
#             btn_layout.addWidget(submit_btn)
            
#             right_layout.addLayout(btn_layout)
        
#         content_split.addWidget(right_panel)
#         content_split.setSizes([400, 500])
        
#         main_layout.addWidget(content_split)
        
#         # Refresh button
#         refresh_btn = QPushButton("🔄 REFRESH")
#         refresh_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#                 padding: 8px;
#                 border-radius: 8px;
#                 font-weight: bold;
#             }}
#         """)
#         refresh_btn.clicked.connect(self.load_interviews)
#         main_layout.addWidget(refresh_btn)
    
#     def create_stat_card(self, label, value):
#         card = QFrame()
#         card.setMinimumWidth(120)
#         card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: white;
#                 border-radius: 12px;
#             }}
#         """)
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(15, 10, 15, 10)
        
#         value_label = QLabel(value)
#         value_label.setFont(QFont("Arial", 22, QFont.Bold))
#         value_label.setStyleSheet(f"color: {COLORS['accent']};")
#         value_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(value_label)
        
#         name_label = QLabel(label)
#         name_label.setStyleSheet(f"color: {COLORS['primary']};")
#         name_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(name_label)
        
#         return card
    
#     def load_interviews(self):
#         self.interviews_list.clear()
        
#         try:
#             if self.role == 'employer':
#                 employer_id = self.db.get_employer_id(self.user_id)
#                 interviews = self.db.get_interviews_for_employer(employer_id)
#             else:
#                 seeker_id = self.db.get_seeker_id(self.user_id)
#                 interviews = self.db.get_interviews_for_seeker(seeker_id)
            
#             stats = {'Scheduled': 0, 'Completed': 0, 'Cancelled': 0}
            
#             for interview in interviews:
#                 status = interview.get('interview_status', 'Scheduled')
#                 stats[status] = stats.get(status, 0) + 1
                
#                 # Format date and time
#                 scheduled_date = interview.get('scheduled_date')
#                 scheduled_time = interview.get('scheduled_time')
                
#                 if scheduled_date:
#                     if hasattr(scheduled_date, 'strftime'):
#                         date_str = scheduled_date.strftime("%Y-%m-%d")
#                     else:
#                         date_str = str(scheduled_date)
#                 else:
#                     date_str = "Date not set"
                
#                 if scheduled_time:
#                     if hasattr(scheduled_time, 'strftime'):
#                         time_str = scheduled_time.strftime("%I:%M %p")
#                     else:
#                         time_str = str(scheduled_time)
#                 else:
#                     time_str = "Time not set"
                
#                 if self.role == 'employer':
#                     text = f"""📅 {date_str} at {time_str}
# 👤 Candidate: {interview.get('first_name', 'Unknown')} {interview.get('last_name', '')}
# 💼 Job: {interview.get('title', 'Unknown')}
# 📊 Status: {status}"""
#                 else:
#                     text = f"""📅 {date_str} at {time_str}
# 🏢 Company: {interview.get('company_name', 'Unknown')}
# 💼 Job: {interview.get('title', 'Unknown')}
# 📊 Status: {status}"""
                
#                 item = QListWidgetItem(text)
#                 item.setData(Qt.UserRole, interview.get('interview_id'))
#                 self.interviews_list.addItem(item)
            
#             # Update stats cards
#             self.scheduled_card.layout().itemAt(0).widget().setText(str(stats.get('Scheduled', 0)))
#             self.completed_card.layout().itemAt(0).widget().setText(str(stats.get('Completed', 0)))
#             self.cancelled_card.layout().itemAt(0).widget().setText(str(stats.get('Cancelled', 0)))
            
#         except Exception as e:
#             print(f"Load interviews error: {e}")
#             self.interviews_list.addItem("Error loading interviews")
    
#     def on_interview_selected(self, item):
#         self.current_interview_id = item.data(Qt.UserRole)
#         self.load_interview_details()
    
#     def load_interview_details(self):
#         if not self.current_interview_id:
#             return
        
#         try:
#             cursor = self.db.conn.cursor()
            
#             if self.role == 'employer':
#                 cursor.execute("""
#                     SELECT i.*, a.application_id, j.title, js.first_name, js.last_name, 
#                            js.email, js.phone
#                     FROM interviews i
#                     JOIN applications a ON i.application_id = a.application_id
#                     JOIN jobs j ON a.job_id = j.job_id
#                     JOIN job_seekers js ON a.seeker_id = js.seeker_id
#                     WHERE i.interview_id = %s
#                 """, (self.current_interview_id,))
#             else:
#                 cursor.execute("""
#                     SELECT i.*, a.application_id, j.title, e.company_name, e.website_url
#                     FROM interviews i
#                     JOIN applications a ON i.application_id = a.application_id
#                     JOIN jobs j ON a.job_id = j.job_id
#                     JOIN employers e ON j.employer_id = e.employer_id
#                     WHERE i.interview_id = %s
#                 """, (self.current_interview_id,))
            
#             interview = cursor.fetchone()
#             cursor.close()
            
#             if interview:
#                 # Format date and time nicely
#                 scheduled_date = interview.get('scheduled_date')
#                 scheduled_time = interview.get('scheduled_time')
                
#                 if scheduled_date and hasattr(scheduled_date, 'strftime'):
#                     date_str = scheduled_date.strftime("%B %d, %Y")
#                 else:
#                     date_str = str(scheduled_date) if scheduled_date else "Not set"
                
#                 if scheduled_time and hasattr(scheduled_time, 'strftime'):
#                     time_str = scheduled_time.strftime("%I:%M %p")
#                 else:
#                     time_str = str(scheduled_time) if scheduled_time else "Not set"
                
#                 duration = interview.get('duration_minutes', 60)
#                 interview_type = interview.get('interview_type', 'Online')
#                 status = interview.get('interview_status', 'Scheduled')
#                 result = interview.get('result', 'Pending')
                
#                 # Build formatted details text
#                 details = f"""
# <b>📅 Date:</b> {date_str}<br>
# <b>⏰ Time:</b> {time_str}<br>
# <b>⏱️ Duration:</b> {duration} minutes<br>
# <b>📞 Type:</b> {interview_type}<br>
# <b>📊 Status:</b> {status}<br>
# <b>🎯 Result:</b> {result}<br>
# """
#                 if interview.get('meeting_link'):
#                     details += f'<b>🔗 Meeting Link:</b> <a href="{interview["meeting_link"]}">{interview["meeting_link"]}</a><br>'
#                 if interview.get('interview_location'):
#                     details += f'<b>📍 Location:</b> {interview["interview_location"]}<br>'
#                 if interview.get('interviewer_name'):
#                     details += f'<b>👨‍💼 Interviewer:</b> {interview["interviewer_name"]}<br>'
#                 if interview.get('notes'):
#                     details += f'<b>📝 Notes:</b> {interview["notes"]}<br>'
#                 if interview.get('feedback'):
#                     details += f'<b>💬 Feedback:</b> {interview["feedback"]}<br>'
                
#                 self.details_label.setText(details)
                
#                 if self.role == 'employer' and hasattr(self, 'feedback_input'):
#                     self.feedback_input.setText(interview.get('feedback', ''))
#                     result = interview.get('result', 'Pending')
#                     idx = self.result_combo.findText(result)
#                     if idx >= 0:
#                         self.result_combo.setCurrentIndex(idx)
                    
#         except Exception as e:
#             print(f"Load details error: {e}")
#             self.details_label.setText("Error loading interview details")
    
#     def mark_completed(self):
#         if not self.current_interview_id:
#             QMessageBox.warning(self, "Error", "Please select an interview first")
#             return
        
#         if self.db.update_interview_status(self.current_interview_id, 'Completed', None, None):
#             QMessageBox.information(self, "Success", "Interview marked as completed")
#             self.load_interviews()
#             self.load_interview_details()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update status")
    
#     def cancel_interview(self):
#         if not self.current_interview_id:
#             QMessageBox.warning(self, "Error", "Please select an interview first")
#             return
        
#         reply = QMessageBox.question(self, "Confirm", "Are you sure you want to cancel this interview?",
#                                      QMessageBox.Yes | QMessageBox.No)
#         if reply == QMessageBox.Yes:
#             if self.db.update_interview_status(self.current_interview_id, 'Cancelled', None, None):
#                 QMessageBox.information(self, "Success", "Interview cancelled")
#                 self.load_interviews()
#                 self.load_interview_details()
#             else:
#                 QMessageBox.warning(self, "Error", "Failed to cancel interview")
    
#     def submit_feedback(self):
#         if not self.current_interview_id:
#             QMessageBox.warning(self, "Error", "Please select an interview first")
#             return
        
#         feedback = self.feedback_input.toPlainText()
#         result = self.result_combo.currentText()
        
#         if self.db.update_interview_status(self.current_interview_id, 'Completed', feedback, result):
#             QMessageBox.information(self, "Success", "Feedback submitted successfully")
#             self.load_interviews()
#             self.load_interview_details()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to submit feedback")



from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS
from datetime import datetime, timedelta


def _fmt_date(val):
    """Return a human-readable date string regardless of type."""
    if val is None:
        return "Not set"
    if hasattr(val, 'strftime'):
        return val.strftime("%d %B %Y")          # e.g. 15 June 2025
    s = str(val)
    # Try parsing common DB formats
    for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s[:len(fmt)], fmt).strftime("%d %B %Y")
        except ValueError:
            pass
    return s


def _fmt_time(val):
    """Return HH:MM AM/PM regardless of type."""
    if val is None:
        return "Not set"
    if hasattr(val, 'strftime'):
        return val.strftime("%I:%M %p")
    # timedelta (MySQL TIME returns timedelta)
    if isinstance(val, timedelta):
        total_secs = int(val.total_seconds())
        h, rem = divmod(total_secs, 3600)
        m = rem // 60
        period = "AM" if h < 12 else "PM"
        h12 = h % 12 or 12
        return f"{h12:02d}:{m:02d} {period}"
    s = str(val)
    try:
        parts = s.split(":")
        h, m = int(parts[0]), int(parts[1])
        period = "AM" if h < 12 else "PM"
        h12 = h % 12 or 12
        return f"{h12:02d}:{m:02d} {period}"
    except Exception:
        return s


class InterviewWindow(QMainWindow):
    def __init__(self, db, user_id, role):
        super().__init__()
        self.db   = db
        self.user_id = user_id
        self.role = role          # 'employer' or 'seeker'
        self.current_interview_id = None

        self.setWindowTitle("Interview Management")
        self.setMinimumSize(920, 660)
        self.resize(960, 710)
        self.setStyleSheet(f"background-color:{COLORS['background']};")

        self.center()
        self.setup_ui()
        self.load_interviews()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-960)//2, (sg.height()-710)//2, 960, 710)

    # ── UI ────────────────────────────────────────────────────────────────────
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main = QVBoxLayout(central)
        main.setSpacing(14)
        main.setContentsMargins(20, 20, 20, 20)

        # Header
        header = QFrame()
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['primary']};
                border-radius: 14px;
            }}
        """)
        header.setFixedHeight(62)
        hl = QHBoxLayout(header)

        title = QLabel("📅  INTERVIEW MANAGEMENT")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setStyleSheet(f"color:{COLORS['accent']};")
        hl.addWidget(title)
        hl.addStretch()

        close_btn = QPushButton("CLOSE")
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color:{COLORS['error']};color:white;
                padding:6px 20px;border-radius:8px;font-weight:bold;
            }}
        """)
        close_btn.clicked.connect(self.close)
        hl.addWidget(close_btn)
        main.addWidget(header)

        # Stat cards
        stats_frame = QFrame()
        sl = QHBoxLayout(stats_frame)
        sl.setSpacing(14)
        self.scheduled_card  = self._stat_card("📅 Scheduled",  "0")
        self.completed_card  = self._stat_card("✅ Completed",   "0")
        self.cancelled_card  = self._stat_card("❌ Cancelled",   "0")
        sl.addWidget(self.scheduled_card)
        sl.addWidget(self.completed_card)
        sl.addWidget(self.cancelled_card)
        main.addWidget(stats_frame)

        # Split view
        splitter = QSplitter(Qt.Horizontal)

        # Left – list
        left = QFrame()
        left.setStyleSheet(f"QFrame{{background-color:{COLORS['card']};border-radius:10px;}}")
        ll = QVBoxLayout(left)
        ll.setContentsMargins(10,10,10,10)
        ll.setSpacing(8)

        list_label = QLabel("📋  INTERVIEWS")
        list_label.setFont(QFont("Arial", 13, QFont.Bold))
        list_label.setStyleSheet(f"color:{COLORS['primary']};")
        ll.addWidget(list_label)

        self.interviews_list = QListWidget()
        self.interviews_list.setStyleSheet(f"""
            QListWidget {{
                background-color: white;
                border-radius: 8px;
                padding: 6px;
            }}
            QListWidget::item {{
                background-color: white;
                margin: 4px;
                padding: 10px;
                border-radius: 8px;
                border: 1px solid #ddd;
            }}
            QListWidget::item:selected {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        self.interviews_list.itemClicked.connect(self._on_selected)
        ll.addWidget(self.interviews_list)
        splitter.addWidget(left)

        # Right – details
        right = QFrame()
        right.setStyleSheet(f"QFrame{{background-color:{COLORS['card']};border-radius:10px;}}")
        rl = QVBoxLayout(right)
        rl.setContentsMargins(15,15,15,15)
        rl.setSpacing(10)

        details_title = QLabel("📌  INTERVIEW DETAILS")
        details_title.setFont(QFont("Arial", 13, QFont.Bold))
        details_title.setStyleSheet(f"color:{COLORS['primary']};")
        rl.addWidget(details_title)

        # Scrollable details area
        det_scroll = QScrollArea()
        det_scroll.setWidgetResizable(True)
        det_scroll.setStyleSheet("border:none;background:transparent;")
        det_widget = QWidget()
        det_widget.setStyleSheet("background-color:white;border-radius:10px;")
        det_inner = QVBoxLayout(det_widget)
        det_inner.setContentsMargins(12, 12, 12, 12)

        self.details_label = QLabel("Select an interview to view details.")
        self.details_label.setWordWrap(True)
        self.details_label.setTextFormat(Qt.RichText)
        self.details_label.setOpenExternalLinks(True)
        self.details_label.setStyleSheet("font-size:13px;line-height:1.7;")
        det_inner.addWidget(self.details_label)
        det_inner.addStretch()
        det_scroll.setWidget(det_widget)
        rl.addWidget(det_scroll)

        # Employer-only feedback section
        if self.role == 'employer':
            sep = QFrame()
            sep.setFrameShape(QFrame.HLine)
            sep.setStyleSheet("background-color:#ddd;max-height:1px;margin:4px 0;")
            rl.addWidget(sep)

            fb_lbl = QLabel("📝  INTERVIEW FEEDBACK")
            fb_lbl.setFont(QFont("Arial", 12, QFont.Bold))
            fb_lbl.setStyleSheet(f"color:{COLORS['primary']};")
            rl.addWidget(fb_lbl)

            self.feedback_input = QTextEdit()
            self.feedback_input.setPlaceholderText("Enter feedback about the candidate…")
            self.feedback_input.setMaximumHeight(90)
            self.feedback_input.setStyleSheet("""
                QTextEdit {
                    background-color:white;border-radius:8px;
                    padding:8px;border:1px solid #ddd;
                }
            """)
            rl.addWidget(self.feedback_input)

            res_row = QHBoxLayout()
            res_row.addWidget(QLabel("Result:"))
            self.result_combo = QComboBox()
            self.result_combo.addItems(["Pending", "Selected", "Rejected", "On Hold"])
            self.result_combo.setStyleSheet("padding:6px;border-radius:6px;border:1px solid #ddd;")
            res_row.addWidget(self.result_combo)
            res_row.addStretch()
            rl.addLayout(res_row)

            btn_row = QHBoxLayout()
            btn_row.setSpacing(8)

            comp_btn = QPushButton("✓ Mark Completed")
            comp_btn.setStyleSheet(
                f"background-color:{COLORS['success']};color:white;padding:8px;border-radius:6px;font-weight:bold;"
            )
            comp_btn.clicked.connect(self._mark_completed)
            btn_row.addWidget(comp_btn)

            canc_btn = QPushButton("✗ Cancel Interview")
            canc_btn.setStyleSheet(
                f"background-color:{COLORS['error']};color:white;padding:8px;border-radius:6px;font-weight:bold;"
            )
            canc_btn.clicked.connect(self._cancel_interview)
            btn_row.addWidget(canc_btn)

            sub_btn = QPushButton("Submit Feedback")
            sub_btn.setStyleSheet(
                f"background-color:{COLORS['accent']};color:{COLORS['primary']};padding:8px;border-radius:6px;font-weight:bold;"
            )
            sub_btn.clicked.connect(self._submit_feedback)
            btn_row.addWidget(sub_btn)

            rl.addLayout(btn_row)

        splitter.addWidget(right)
        splitter.setSizes([380, 520])
        main.addWidget(splitter)

        # Refresh button
        ref_btn = QPushButton("🔄  REFRESH")
        ref_btn.setStyleSheet(f"""
            QPushButton {{
                background-color:{COLORS['secondary']};color:white;
                padding:8px;border-radius:8px;font-weight:bold;
            }}
        """)
        ref_btn.clicked.connect(self.load_interviews)
        main.addWidget(ref_btn)

    # ── data loading ──────────────────────────────────────────────────────────
    def load_interviews(self):
        self.interviews_list.clear()
        try:
            if self.role == 'employer':
                eid = self.db.get_employer_id(self.user_id)
                interviews = self.db.get_interviews_for_employer(eid)
            else:
                sid = self.db.get_seeker_id(self.user_id)
                interviews = self.db.get_interviews_for_seeker(sid)

            stats = {'Scheduled': 0, 'Completed': 0, 'Cancelled': 0}

            for iv in interviews:
                status = iv.get('interview_status', 'Scheduled')
                stats[status] = stats.get(status, 0) + 1

                date_str = _fmt_date(iv.get('scheduled_date'))
                time_str = _fmt_time(iv.get('scheduled_time'))

                if self.role == 'employer':
                    text = (
                        f"📅  {date_str}  at  {time_str}\n"
                        f"👤  {iv.get('first_name','')} {iv.get('last_name','')}\n"
                        f"💼  {iv.get('title','Unknown')}\n"
                        f"📊  {status}"
                    )
                else:
                    text = (
                        f"📅  {date_str}  at  {time_str}\n"
                        f"🏢  {iv.get('company_name','Unknown')}\n"
                        f"💼  {iv.get('title','Unknown')}\n"
                        f"📊  {status}"
                    )

                item = QListWidgetItem(text)
                item.setData(Qt.UserRole, iv.get('interview_id'))
                self.interviews_list.addItem(item)

            self.scheduled_card.layout().itemAt(0).widget().setText(str(stats.get('Scheduled', 0)))
            self.completed_card.layout().itemAt(0).widget().setText(str(stats.get('Completed', 0)))
            self.cancelled_card.layout().itemAt(0).widget().setText(str(stats.get('Cancelled', 0)))

        except Exception as ex:
            print(f"Load interviews error: {ex}")
            self.interviews_list.addItem("Error loading interviews – check console.")

    def _on_selected(self, item):
        self.current_interview_id = item.data(Qt.UserRole)
        self._load_details()

    def _load_details(self):
        if not self.current_interview_id:
            return
        try:
            cursor = self.db.conn.cursor()
            if self.role == 'employer':
                cursor.execute("""
                    SELECT i.*, j.title, js.first_name, js.last_name,
                           u.email, js.phone
                    FROM interviews i
                    JOIN applications a ON i.application_id = a.application_id
                    JOIN jobs j ON a.job_id = j.job_id
                    JOIN job_seekers js ON a.seeker_id = js.seeker_id
                    JOIN users u ON js.user_id = u.user_id
                    WHERE i.interview_id=%s
                """, (self.current_interview_id,))
            else:
                cursor.execute("""
                    SELECT i.*, j.title, e.company_name
                    FROM interviews i
                    JOIN applications a ON i.application_id = a.application_id
                    JOIN jobs j ON a.job_id = j.job_id
                    JOIN employers e ON j.employer_id = e.employer_id
                    WHERE i.interview_id=%s
                """, (self.current_interview_id,))

            iv = cursor.fetchone()
            cursor.close()

            if not iv:
                self.details_label.setText("Interview details not found.")
                return

            date_str = _fmt_date(iv.get('scheduled_date'))
            time_str = _fmt_time(iv.get('scheduled_time'))

            html = f"""
<b>📅 Date:</b> {date_str}<br>
<b>⏰ Time:</b> {time_str}<br>
<b>⏱️ Duration:</b> {iv.get('duration_minutes', 60)} minutes<br>
<b>📞 Type:</b> {iv.get('interview_type', 'Online')}<br>
<b>📊 Status:</b> {iv.get('interview_status', 'Scheduled')}<br>
<b>🎯 Result:</b> {iv.get('result', 'Pending')}<br>
"""
            if iv.get('meeting_link'):
                link = iv['meeting_link']
                html += f'<b>🔗 Meeting Link:</b> <a href="{link}">{link}</a><br>'
            if iv.get('interview_location'):
                html += f"<b>📍 Location:</b> {iv['interview_location']}<br>"
            if iv.get('interviewer_name'):
                html += f"<b>👨‍💼 Interviewer:</b> {iv['interviewer_name']}<br>"
            if self.role == 'employer':
                html += f"<b>👤 Candidate:</b> {iv.get('first_name','')} {iv.get('last_name','')}<br>"
                html += f"<b>📧 Email:</b> {iv.get('email','')}<br>"
                html += f"<b>📱 Phone:</b> {iv.get('phone','')}<br>"
            else:
                html += f"<b>🏢 Company:</b> {iv.get('company_name','')}<br>"
            html += f"<b>💼 Job:</b> {iv.get('title','')}<br>"
            if iv.get('notes'):
                html += f"<b>📝 Notes:</b> {iv['notes']}<br>"
            if iv.get('feedback'):
                html += f"<b>💬 Feedback:</b> {iv['feedback']}<br>"

            self.details_label.setText(html)

            if self.role == 'employer' and hasattr(self, 'feedback_input'):
                self.feedback_input.setText(iv.get('feedback', '') or "")
                idx = self.result_combo.findText(iv.get('result', 'Pending'))
                if idx >= 0:
                    self.result_combo.setCurrentIndex(idx)

        except Exception as ex:
            print(f"Load details error: {ex}")
            self.details_label.setText("Error loading details.")

    # ── employer actions ──────────────────────────────────────────────────────
    def _mark_completed(self):
        if not self.current_interview_id:
            QMessageBox.warning(self, "Error", "Please select an interview first.")
            return
        if self.db.update_interview_status(self.current_interview_id, 'Completed'):
            QMessageBox.information(self, "Success", "Interview marked as Completed.")
            self.load_interviews()
            self._load_details()
        else:
            QMessageBox.warning(self, "Error", "Failed to update status.")

    def _cancel_interview(self):
        if not self.current_interview_id:
            QMessageBox.warning(self, "Error", "Please select an interview first.")
            return
        reply = QMessageBox.question(
            self, "Confirm",
            "Are you sure you want to cancel this interview?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.db.update_interview_status(self.current_interview_id, 'Cancelled'):
                QMessageBox.information(self, "Success", "Interview cancelled.")
                self.load_interviews()
                self._load_details()
            else:
                QMessageBox.warning(self, "Error", "Failed to cancel interview.")

    def _submit_feedback(self):
        if not self.current_interview_id:
            QMessageBox.warning(self, "Error", "Please select an interview first.")
            return
        feedback = self.feedback_input.toPlainText().strip()
        result   = self.result_combo.currentText()
        if self.db.update_interview_status(
                self.current_interview_id, 'Completed', feedback, result):
            QMessageBox.information(self, "Success", "Feedback submitted successfully.")
            self.load_interviews()
            self._load_details()
        else:
            QMessageBox.warning(self, "Error", "Failed to submit feedback.")

    # ── helpers ───────────────────────────────────────────────────────────────
    @staticmethod
    def _stat_card(label, value):
        card = QFrame()
        card.setMinimumWidth(120)
        card.setStyleSheet("QFrame{background-color:white;border-radius:12px;}")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(14, 10, 14, 10)
        val_lbl = QLabel(value)
        val_lbl.setFont(QFont("Arial", 22, QFont.Bold))
        val_lbl.setStyleSheet(f"color:{COLORS['accent']};")
        val_lbl.setAlignment(Qt.AlignCenter)
        lay.addWidget(val_lbl)
        name_lbl = QLabel(label)
        name_lbl.setStyleSheet(f"color:{COLORS['primary']};")
        name_lbl.setAlignment(Qt.AlignCenter)
        lay.addWidget(name_lbl)
        return card