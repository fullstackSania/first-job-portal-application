
# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from interview_window import InterviewWindow
# from ratings_window import RatingsWindow
# from messages_window import MessagesWindow

# class SeekerDashboard(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.seeker_id = self.db.get_seeker_id(user_id)
        
#         self.setWindowTitle("Job Seeker Dashboard")
#         self.setMinimumSize(1000, 700)
#         self.resize(1100, 800)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_jobs()
#         self.load_applications()
#         self.load_saved_jobs()
#         self.load_recommendations()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 1100) // 2
#         y = (screen.height() - 800) // 2
#         self.setGeometry(x, y, 1100, 800)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         main_layout = QVBoxLayout(central)
#         main_layout.setSpacing(15)
#         main_layout.setContentsMargins(20, 20, 20, 20)
        
#         # Scroll area
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none; background: transparent;")
#         scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
#         scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
#         content_widget = QWidget()
#         content_layout = QVBoxLayout(content_widget)
#         content_layout.setSpacing(15)
#         content_layout.setContentsMargins(0, 0, 0, 0)
        
#         # Header
#         header = QFrame()
#         header.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['primary']};
#                 border-radius: 15px;
#             }}
#         """)
#         header.setMinimumHeight(70)
#         header.setMaximumHeight(70)
#         header_layout = QHBoxLayout(header)
        
#         title = QLabel("🔍 JOB SEEKER DASHBOARD")
#         title.setFont(QFont("Arial", 20, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         # Header Buttons
#         messages_btn = QPushButton("💬 MESSAGES")
#         messages_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         messages_btn.clicked.connect(self.open_messages)
#         header_layout.addWidget(messages_btn)
        
#         profile_btn = QPushButton("👤 MY PROFILE")
#         profile_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         profile_btn.clicked.connect(self.open_profile)
#         header_layout.addWidget(profile_btn)
        
#         logout_btn = QPushButton("LOGOUT")
#         logout_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         logout_btn.clicked.connect(self.logout)
#         header_layout.addWidget(logout_btn)
        
#         content_layout.addWidget(header)
        
#         # Search Bar - Single search box with filter hints
#         search_frame = QFrame()
#         search_frame.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 15px;
#             }}
#         """)
#         search_layout = QVBoxLayout(search_frame)
#         search_layout.setSpacing(10)
        
#         # Search input with placeholder showing all filter options
#         self.search_input = QLineEdit()
#         self.search_input.setPlaceholderText("🔎 Search by: Job Title, Company, Location, Industry, Skills, or Salary (e.g., >50000)")
#         self.search_input.setStyleSheet("padding: 12px; border-radius: 8px; border: 1px solid #14213D; font-size: 13px;")
#         search_layout.addWidget(self.search_input)
        
#         # Buttons row
#         button_layout = QHBoxLayout()
        
#         search_btn = QPushButton("SEARCH")
#         search_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 10px 25px; border-radius: 8px; font-weight: bold;")
#         search_btn.clicked.connect(self.search_jobs)
#         button_layout.addWidget(search_btn)
        
#         clear_btn = QPushButton("CLEAR")
#         clear_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 10px 20px; border-radius: 8px; font-weight: bold;")
#         clear_btn.clicked.connect(self.clear_search)
#         button_layout.addWidget(clear_btn)
        
#         button_layout.addStretch()
        
#         # Filter hints label
#         filter_hint = QLabel("💡 Tip: You can search by location (e.g., 'Remote'), industry (e.g., 'IT'), skills (e.g., 'Python'), or salary (e.g., '>50000')")
#         filter_hint.setStyleSheet(f"color: {COLORS['secondary']}; font-size: 11px; padding: 5px;")
#         filter_hint.setWordWrap(True)
        
#         search_layout.addLayout(button_layout)
#         search_layout.addWidget(filter_hint)
        
#         content_layout.addWidget(search_frame)
        
#         # Tabs
#         self.tabs = QTabWidget()
#         self.tabs.setStyleSheet(f"""
#             QTabWidget::pane {{
#                 background-color: {COLORS['background']};
#                 border: none;
#             }}
#             QTabBar::tab {{
#                 background-color: {COLORS['card']};
#                 color: {COLORS['primary']};
#                 padding: 10px 25px;
#                 margin: 5px;
#                 border-radius: 8px;
#                 font-weight: bold;
#             }}
#             QTabBar::tab:selected {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
        
#         # All Jobs Tab
#         jobs_tab = QWidget()
#         jobs_layout = QVBoxLayout(jobs_tab)
        
#         self.jobs_list = QListWidget()
#         self.jobs_list.setStyleSheet(f"""
#             QListWidget {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#                 padding: 10px;
#             }}
#             QListWidget::item {{
#                 background-color: white;
#                 margin: 5px;
#                 padding: 15px;
#                 border-radius: 8px;
#             }}
#         """)
#         jobs_layout.addWidget(self.jobs_list)
        
#         jobs_btn_layout = QHBoxLayout()
        
#         apply_btn = QPushButton("📝 APPLY FOR SELECTED JOB")
#         apply_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 10px; border-radius: 8px; font-weight: bold;")
#         apply_btn.clicked.connect(self.apply_job)
#         jobs_btn_layout.addWidget(apply_btn)
        
#         save_btn = QPushButton("❤️ SAVE FOR LATER")
#         save_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 10px; border-radius: 8px; font-weight: bold;")
#         save_btn.clicked.connect(self.save_current_job)
#         jobs_btn_layout.addWidget(save_btn)
        
#         jobs_layout.addLayout(jobs_btn_layout)
#         self.tabs.addTab(jobs_tab, "📋 ALL JOBS")
        
#         # My Applications Tab
#         apps_tab = QWidget()
#         apps_layout = QVBoxLayout(apps_tab)
        
#         self.apps_list = QListWidget()
#         self.apps_list.setStyleSheet(f"""
#             QListWidget {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#                 padding: 10px;
#             }}
#             QListWidget::item {{
#                 background-color: white;
#                 margin: 5px;
#                 padding: 15px;
#                 border-radius: 8px;
#             }}
#         """)
#         apps_layout.addWidget(self.apps_list)
        
#         apps_btn_layout = QHBoxLayout()
        
#         rate_btn = QPushButton("⭐ RATE EMPLOYER")
#         rate_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 10px; border-radius: 8px;")
#         rate_btn.clicked.connect(self.rate_employer)
#         apps_btn_layout.addWidget(rate_btn)
        
#         interviews_btn = QPushButton("📅 MY INTERVIEWS")
#         interviews_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 10px; border-radius: 8px;")
#         interviews_btn.clicked.connect(self.open_interviews)
#         apps_btn_layout.addWidget(interviews_btn)
        
#         apps_layout.addLayout(apps_btn_layout)
#         self.tabs.addTab(apps_tab, "📌 MY APPLICATIONS")
        
#         # Saved Jobs Tab
#         saved_tab = QWidget()
#         saved_layout = QVBoxLayout(saved_tab)
        
#         self.saved_list = QListWidget()
#         self.saved_list.setStyleSheet(f"""
#             QListWidget {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#                 padding: 10px;
#             }}
#             QListWidget::item {{
#                 background-color: white;
#                 margin: 5px;
#                 padding: 15px;
#                 border-radius: 8px;
#             }}
#         """)
#         saved_layout.addWidget(self.saved_list)
        
#         unsave_btn = QPushButton("❤️ REMOVE FROM SAVED")
#         unsave_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 10px; border-radius: 8px;")
#         unsave_btn.clicked.connect(self.unsave_job)
#         saved_layout.addWidget(unsave_btn)
        
#         self.tabs.addTab(saved_tab, "❤️ SAVED JOBS")
        
#         # Recommendations Tab
#         rec_tab = QWidget()
#         rec_layout = QVBoxLayout(rec_tab)
        
#         rec_title = QLabel("🎯 RECOMMENDED FOR YOU")
#         rec_title.setFont(QFont("Arial", 14, QFont.Bold))
#         rec_title.setStyleSheet(f"color: {COLORS['primary']};")
#         rec_title.setAlignment(Qt.AlignCenter)
#         rec_layout.addWidget(rec_title)
        
#         self.rec_list = QListWidget()
#         self.rec_list.setStyleSheet(f"""
#             QListWidget {{
#                 background-color: {COLORS['card']};
#                 border-radius: 10px;
#                 padding: 10px;
#             }}
#             QListWidget::item {{
#                 background-color: white;
#                 margin: 5px;
#                 padding: 15px;
#                 border-radius: 8px;
#             }}
#         """)
#         rec_layout.addWidget(self.rec_list)
        
#         refresh_rec_btn = QPushButton("🔄 REFRESH RECOMMENDATIONS")
#         refresh_rec_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 10px; border-radius: 8px;")
#         refresh_rec_btn.clicked.connect(self.load_recommendations)
#         rec_layout.addWidget(refresh_rec_btn)
        
#         self.tabs.addTab(rec_tab, "🎯 RECOMMENDED")
        
#         content_layout.addWidget(self.tabs)
#         content_layout.addStretch()
        
#         scroll.setWidget(content_widget)
#         main_layout.addWidget(scroll)
    
#     def load_jobs(self):
#         self.jobs_list.clear()
#         jobs = self.db.get_all_active_jobs()
        
#         if not jobs:
#             self.jobs_list.addItem("No jobs available at the moment.")
#             return
        
#         for job in jobs:
#             featured = "⭐ " if job.get('is_featured') else ""
#             salary_min = job.get('salary_min')
#             salary_max = job.get('salary_max')
#             if salary_min and salary_max:
#                 salary = f"${salary_min:,.0f} - ${salary_max:,.0f}"
#             else:
#                 salary = "Salary not specified"
#             text = f"{featured}{job.get('title', 'Unknown Title')}\n🏢 {job.get('company_name', 'Unknown Company')} | 📍 {job.get('location', 'Unknown Location')} | 💰 {salary}\n📝 {job.get('description', '')[:100]}..."
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job.get('job_id'))
#             self.jobs_list.addItem(item)
    
#     def search_jobs(self):
#         keyword = self.search_input.text().strip()
        
#         if not keyword:
#             self.load_jobs()
#             return
        
#         self.jobs_list.clear()
#         all_jobs = self.db.get_all_active_jobs()
        
#         if not all_jobs:
#             self.jobs_list.addItem("No jobs available.")
#             return
        
#         filtered_jobs = []
#         keyword_lower = keyword.lower()
        
#         # Check if keyword contains salary format (e.g., >50000, >50000, min 50000)
#         import re
#         salary_value = None
#         salary_pattern = r'>?(\d{4,})'
#         salary_match = re.search(salary_pattern, keyword)
#         if salary_match:
#             salary_value = int(salary_match.group(1))
        
#         for job in all_jobs:
#             # Get all job fields for matching
#             title = job.get('title', '').lower()
#             company = job.get('company_name', '').lower()
#             location = job.get('location', '').lower()
#             description = job.get('description', '').lower()
#             requirements = job.get('requirements', '').lower()
#             industry = job.get('industry', '').lower()
#             job_salary_min = job.get('salary_min')
            
#             # Check each filter condition
#             match_found = False
            
#             # 1. Check by location
#             if keyword_lower in location:
#                 match_found = True
            
#             # 2. Check by industry
#             if not match_found and keyword_lower in industry:
#                 match_found = True
            
#             # 3. Check by skills (in requirements or description)
#             if not match_found and (keyword_lower in requirements or keyword_lower in description):
#                 match_found = True
            
#             # 4. Check by job title
#             if not match_found and keyword_lower in title:
#                 match_found = True
            
#             # 5. Check by company name
#             if not match_found and keyword_lower in company:
#                 match_found = True
            
#             # 6. Check by salary (if salary specified in search)
#             if not match_found and salary_value and job_salary_min:
#                 if job_salary_min >= salary_value:
#                     match_found = True
            
#             if match_found:
#                 filtered_jobs.append(job)
        
#         if not filtered_jobs:
#             self.jobs_list.addItem(f"No jobs found matching '{keyword}'")
#             return
        
#         for job in filtered_jobs:
#             featured = "⭐ " if job.get('is_featured') else ""
#             salary_min = job.get('salary_min')
#             salary_max = job.get('salary_max')
#             if salary_min and salary_max:
#                 salary = f"${salary_min:,.0f} - ${salary_max:,.0f}"
#             else:
#                 salary = "Salary not specified"
#             text = f"{featured}{job.get('title', 'Unknown Title')}\n🏢 {job.get('company_name', 'Unknown Company')} | 📍 {job.get('location', 'Unknown Location')} | 💰 {salary}\n📝 {job.get('description', '')[:100]}..."
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job.get('job_id'))
#             self.jobs_list.addItem(item)
    
#     def clear_search(self):
#         self.search_input.clear()
#         self.load_jobs()
#         QMessageBox.information(self, "Search Cleared", "Showing all jobs.")
    
#     def apply_job(self):
#         current = self.jobs_list.currentItem()
#         if not current:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job_id = current.data(Qt.UserRole)
        
#         if self.db.apply_for_job(job_id, self.seeker_id):
#             QMessageBox.information(self, "Success", "Application submitted!")
#             self.load_applications()
#             self.tabs.setCurrentIndex(1)
#         else:
#             QMessageBox.warning(self, "Error", "You have already applied for this job")
    
#     def save_current_job(self):
#         current = self.jobs_list.currentItem()
#         if not current:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job_id = current.data(Qt.UserRole)
        
#         if self.db.save_job(job_id, self.seeker_id):
#             QMessageBox.information(self, "Success", "Job saved!")
#             self.load_saved_jobs()
#             self.tabs.setCurrentIndex(2)
#         else:
#             QMessageBox.warning(self, "Error", "Job already saved")
    
#     def load_saved_jobs(self):
#         self.saved_list.clear()
#         saved = self.db.get_saved_jobs(self.seeker_id)
        
#         if not saved:
#             self.saved_list.addItem("No saved jobs yet. Click 'SAVE FOR LATER' on jobs you like.")
#             return
        
#         for job in saved:
#             title = job.get('title', 'Unknown Title')
#             company_name = job.get('company_name', 'Unknown Company')
#             location = job.get('location', 'Location not specified')
#             saved_date = job.get('saved_date', 'Date unknown')
            
#             if saved_date and hasattr(saved_date, 'strftime'):
#                 saved_date = saved_date.strftime("%Y-%m-%d")
            
#             text = f"{title}\n🏢 {company_name} | 📍 {location}\n📅 Saved on: {saved_date}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job.get('job_id'))
#             self.saved_list.addItem(item)
    
#     def unsave_job(self):
#         current = self.saved_list.currentItem()
#         if not current:
#             QMessageBox.warning(self, "Error", "Please select a saved job")
#             return
        
#         job_id = current.data(Qt.UserRole)
        
#         if self.db.unsave_job(job_id, self.seeker_id):
#             QMessageBox.information(self, "Success", "Job removed from saved")
#             self.load_saved_jobs()
    
#     def load_applications(self):
#         self.apps_list.clear()
#         apps = self.db.get_my_applications(self.seeker_id)
        
#         if not apps:
#             self.apps_list.addItem("You haven't applied for any jobs yet.")
#             return
        
#         for app in apps:
#             status = app.get('app_status', app.get('status', 'Applied'))
#             interview_icon = " 📅 Interview Scheduled" if app.get('has_interview') else ""
#             text = f"{app.get('title', 'Unknown Title')}\n🏢 {app.get('company_name', 'Unknown Company')}\n📊 Status: {status} | Applied: {app.get('applied_date', 'Unknown Date')}{interview_icon}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, app.get('application_id'))
#             self.apps_list.addItem(item)
    
#     def load_recommendations(self):
#         self.rec_list.clear()
#         jobs = self.db.get_recommended_jobs(self.seeker_id)
        
#         if not jobs:
#             self.rec_list.addItem("No recommendations available. Update your profile with more skills.")
#             return
        
#         for job in jobs:
#             text = f"{job.get('title', 'Unknown Title')}\n🏢 {job.get('company_name', 'Unknown Company')} | 📍 {job.get('location', 'Unknown Location')}\n🎯 Recommended based on your skills"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job.get('job_id'))
#             self.rec_list.addItem(item)
    
#     # ============ WINDOW OPENING METHODS ============
#     def open_profile(self):
#         try:
#             from profile_window import ProfileWindow
#             self.profile_win = ProfileWindow(self.db, self.user_id)
#             self.profile_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open profile: {str(err)}")
    
#     def open_messages(self):
#         try:
#             self.messages_win = MessagesWindow(self.db, self.user_id)
#             self.messages_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open messages: {str(err)}")
    
#     def open_interviews(self):
#         try:
#             self.interview_win = InterviewWindow(self.db, self.user_id, 'seeker')
#             self.interview_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open interviews: {str(err)}")
    
#     def rate_employer(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application to rate")
#             return
        
#         app_id = self.apps_list.currentItem().data(Qt.UserRole)
#         try:
#             self.ratings_win = RatingsWindow(self.db, self.user_id, 'seeker', application_id=app_id)
#             self.ratings_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open ratings: {str(err)}")
    
#     def logout(self):
#         self.close()
#         from login_window import LoginWindow
#         self.login = LoginWindow()
#         self.login.show()





from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS
from interview_window import InterviewWindow
from ratings_window import RatingsWindow
from messages_window import MessagesWindow
import re


class SeekerDashboard(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.seeker_id = self.db.get_seeker_id(user_id)

        self.setWindowTitle("Job Seeker Dashboard")
        self.setMinimumSize(1000, 700)
        self.resize(1150, 820)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        self.center()
        self.setup_ui()
        self.load_jobs()
        self.load_applications()
        self.load_saved_jobs()
        self.load_recommendations()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-1150)//2, (sg.height()-820)//2, 1150, 820)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        ml = QVBoxLayout(central)
        ml.setSpacing(14)
        ml.setContentsMargins(20, 20, 20, 20)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border:none;background:transparent;")
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setSpacing(14)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QFrame()
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['primary']};
                border-radius: 14px;
            }}
        """)
        header.setFixedHeight(68)
        hl = QHBoxLayout(header)
        hl.setContentsMargins(16, 0, 16, 0)

        title = QLabel("🔍  JOB SEEKER DASHBOARD")
        title.setFont(QFont("Arial", 19, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['accent']};")
        hl.addWidget(title)
        hl.addStretch()

        for label, slot, bg, fg in [
            ("💬 MESSAGES",    self.open_messages, COLORS['secondary'], "white"),
            ("👤 MY PROFILE",  self.open_profile,  COLORS['secondary'], "white"),
            ("🚪 LOGOUT",      self.logout,         COLORS['error'],     "white"),
        ]:
            btn = QPushButton(label)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {bg};
                    color: {fg};
                    padding: 8px 14px;
                    border-radius: 8px;
                    font-weight: bold;
                    font-size: 12px;
                }}
                QPushButton:hover {{ opacity: 0.85; }}
            """)
            btn.clicked.connect(slot)
            hl.addWidget(btn)

        layout.addWidget(header)

        # Search bar with advanced filters
        sf = QFrame()
        sf.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 12px;
                padding: 12px;
            }}
        """)
        sl = QVBoxLayout(sf)
        sl.setSpacing(8)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "🔎  Search by Title, Company, Location, Industry, Skills, or Salary (e.g. >50000)"
        )
        self.search_input.setStyleSheet(
            "padding:11px 14px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;"
        )
        self.search_input.returnPressed.connect(self.search_jobs)
        sl.addWidget(self.search_input)

        # Advanced filter row
        advanced_filter_row = QHBoxLayout()
        advanced_filter_row.setSpacing(8)
        
        # Location filter
        self.location_filter = QLineEdit()
        self.location_filter.setPlaceholderText("📍 Location")
        self.location_filter.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.location_filter.textChanged.connect(self.auto_search)
        advanced_filter_row.addWidget(self.location_filter)
        
        # Industry filter
        self.industry_filter = QLineEdit()
        self.industry_filter.setPlaceholderText("🏭 Industry")
        self.industry_filter.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.industry_filter.textChanged.connect(self.auto_search)
        advanced_filter_row.addWidget(self.industry_filter)
        
        # Job Type filter
        self.job_type_filter = QComboBox()
        self.job_type_filter.addItems(["All Types", "Full-time", "Part-time", "Contract", "Remote", "Internship", "Freelance"])
        self.job_type_filter.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.job_type_filter.currentTextChanged.connect(self.auto_search)
        advanced_filter_row.addWidget(self.job_type_filter)
        
        sl.addLayout(advanced_filter_row)

        btn_row = QHBoxLayout()
        for label, slot, bg, fg in [
            ("SEARCH", self.search_jobs,  COLORS['secondary'], "white"),
            ("CLEAR",  self.clear_search, COLORS['error'],     "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(
                f"background-color:{bg};color:{fg};padding:9px 22px;"
                f"border-radius:8px;font-weight:bold;"
            )
            b.clicked.connect(slot)
            btn_row.addWidget(b)
        btn_row.addStretch()
        sl.addLayout(btn_row)

        hint = QLabel(
            "💡 Tip: search by location, industry, job type, or min salary. "
            "Advanced filters work together for precise results."
        )
        hint.setStyleSheet(f"color:{COLORS['secondary']};font-size:11px;")
        hint.setWordWrap(True)
        sl.addWidget(hint)
        layout.addWidget(sf)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{ background-color:{COLORS['background']}; border:none; }}
            QTabBar::tab {{
                background-color:{COLORS['card']};
                color:{COLORS['primary']};
                padding:9px 22px;
                margin:4px;
                border-radius:8px;
                font-weight:bold;
            }}
            QTabBar::tab:selected {{ background-color:{COLORS['secondary']}; color:white; }}
        """)

        # All Jobs Tab
        jt = QWidget(); jl = QVBoxLayout(jt)
        self.jobs_list = self._list_widget()
        jl.addWidget(self.jobs_list)
        jbl = QHBoxLayout()
        for label, slot, bg, fg in [
            ("📝 APPLY FOR JOB",   self.apply_job,        COLORS['success'],   "white"),
            ("❤️ SAVE FOR LATER",  self.save_current_job,  COLORS['accent'],    COLORS['primary']),
            ("🔄 REFRESH JOBS",    self.load_jobs,         COLORS['secondary'], "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(
                f"background-color:{bg};color:{fg};padding:10px;"
                f"border-radius:8px;font-weight:bold;"
            )
            b.clicked.connect(slot)
            jbl.addWidget(b)
        jl.addLayout(jbl)
        self.tabs.addTab(jt, "📋 ALL JOBS")

        # My Applications Tab
        at = QWidget(); al = QVBoxLayout(at)
        self.apps_list = self._list_widget()
        al.addWidget(self.apps_list)
        abl = QHBoxLayout()
        for label, slot, bg, fg in [
            ("⭐ RATE EMPLOYER",   self.rate_employer,    COLORS['accent'],    COLORS['primary']),
            ("📅 MY INTERVIEWS",   self.open_interviews,  COLORS['secondary'], "white"),
            ("🔄 REFRESH",         self.load_applications, COLORS['info'],     "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(
                f"background-color:{bg};color:{fg};padding:10px;"
                f"border-radius:8px;font-weight:bold;"
            )
            b.clicked.connect(slot)
            abl.addWidget(b)
        al.addLayout(abl)
        self.tabs.addTab(at, "📌 MY APPLICATIONS")

        # Saved Jobs Tab
        svt = QWidget(); svl = QVBoxLayout(svt)
        self.saved_list = self._list_widget()
        svl.addWidget(self.saved_list)
        svbl = QHBoxLayout()
        apply_saved_btn = QPushButton("📝 APPLY FROM SAVED")
        apply_saved_btn.setCursor(Qt.PointingHandCursor)
        apply_saved_btn.setStyleSheet(
            f"background-color:{COLORS['success']};color:white;padding:10px;border-radius:8px;font-weight:bold;"
        )
        apply_saved_btn.clicked.connect(self.apply_saved_job)
        svbl.addWidget(apply_saved_btn)
        unsave_btn = QPushButton("🗑️ REMOVE SAVED")
        unsave_btn.setCursor(Qt.PointingHandCursor)
        unsave_btn.setStyleSheet(
            f"background-color:{COLORS['error']};color:white;padding:10px;border-radius:8px;font-weight:bold;"
        )
        unsave_btn.clicked.connect(self.unsave_job)
        svbl.addWidget(unsave_btn)
        svl.addLayout(svbl)
        self.tabs.addTab(svt, "❤️ SAVED JOBS")

        # Recommended Tab
        rt = QWidget(); rl = QVBoxLayout(rt)
        rec_title = QLabel("🎯  JOBS RECOMMENDED FOR YOU  –  Based on your skills & experience")
        rec_title.setFont(QFont("Arial", 13, QFont.Bold))
        rec_title.setStyleSheet(f"color:{COLORS['primary']};")
        rec_title.setAlignment(Qt.AlignCenter)
        rl.addWidget(rec_title)

        rec_hint = QLabel(
            "💡 Update your profile skills to get better recommendations. "
            "These jobs match your skill keywords, experience, and location preferences."
        )
        rec_hint.setStyleSheet(f"color:{COLORS['secondary']};font-size:11px;")
        rec_hint.setAlignment(Qt.AlignCenter)
        rec_hint.setWordWrap(True)
        rl.addWidget(rec_hint)

        self.rec_list = self._list_widget()
        rl.addWidget(self.rec_list)

        rec_btns = QHBoxLayout()
        for label, slot, bg, fg in [
            ("📝 APPLY RECOMMENDED",    self.apply_recommended,     COLORS['success'],   "white"),
            ("🔄 REFRESH",              self.load_recommendations,  COLORS['secondary'], "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(
                f"background-color:{bg};color:{fg};padding:10px;border-radius:8px;font-weight:bold;"
            )
            b.clicked.connect(slot)
            rec_btns.addWidget(b)
        rl.addLayout(rec_btns)
        self.tabs.addTab(rt, "🎯 RECOMMENDED")

        layout.addWidget(self.tabs)
        layout.addStretch()
        scroll.setWidget(content)
        ml.addWidget(scroll)

    def auto_search(self):
        """Automatically search when filters change"""
        self.search_jobs()

    def search_jobs(self):
        keyword = self.search_input.text().strip()
        location = self.location_filter.text().strip().lower()
        industry = self.industry_filter.text().strip().lower()
        job_type = self.job_type_filter.currentText()

        self.jobs_list.clear()
        
        salary_match = re.search(r'>?\s*(\d{4,})', keyword)
        salary_min = int(salary_match.group(1)) if salary_match else None
        kw = keyword.lower()

        matched = []
        for job in self.db.get_all_active_jobs():
            # Check each filter
            match = True
            
            # Search keyword
            if kw:
                fields = [
                    job.get('title', ''), job.get('company_name', ''),
                    job.get('location', ''), job.get('description', ''),
                    job.get('requirements', ''), job.get('industry', ''),
                ]
                if not any(kw in str(f).lower() for f in fields):
                    if not (salary_min and job.get('salary_min') and job['salary_min'] >= salary_min):
                        match = False
            
            # Location filter
            if match and location:
                job_location = job.get('location', '').lower()
                if location not in job_location:
                    match = False
            
            # Industry filter
            if match and industry:
                job_industry = job.get('industry', '').lower()
                if industry not in job_industry:
                    match = False
            
            # Job type filter
            if match and job_type != "All Types":
                if job.get('job_type', '') != job_type:
                    match = False
            
            if match:
                matched.append(job)

        if not matched:
            self.jobs_list.addItem(f"No jobs found matching your criteria.")
            return
            
        for job in matched:
            item = QListWidgetItem(self._job_text(job))
            item.setData(Qt.UserRole, job.get('job_id'))
            self.jobs_list.addItem(item)

    def clear_search(self):
        self.search_input.clear()
        self.location_filter.clear()
        self.industry_filter.clear()
        self.job_type_filter.setCurrentIndex(0)
        self.load_jobs()

    def load_jobs(self):
        self.search_input.clear()
        self.location_filter.clear()
        self.industry_filter.clear()
        self.job_type_filter.setCurrentIndex(0)
        self.jobs_list.clear()
        jobs = self.db.get_all_active_jobs()
        if not jobs:
            self.jobs_list.addItem("No jobs available at the moment.")
            return
        for job in jobs:
            item = QListWidgetItem(self._job_text(job))
            item.setData(Qt.UserRole, job.get('job_id'))
            self.jobs_list.addItem(item)

    def load_applications(self):
        self.apps_list.clear()
        if not self.seeker_id:
            self.apps_list.addItem("Complete your profile to view applications.")
            return
        apps = self.db.get_my_applications(self.seeker_id)
        if not apps:
            self.apps_list.addItem("You haven't applied for any jobs yet.")
            return
        for app in apps:
            status = app.get('app_status', app.get('status', 'Applied'))
            applied_date = app.get('applied_date', '')
            if hasattr(applied_date, 'strftime'):
                applied_date = applied_date.strftime("%d %b %Y")
            else:
                applied_date = str(applied_date)[:10]

            status_icons = {
                'Hired': '✅', 'Rejected': '❌', 'Interview': '📅',
                'Shortlisted': '⭐', 'Reviewed': '👁️', 'Applied': '📋',
            }
            icon = status_icons.get(status, '📋')

            text = (f"{app.get('title','Unknown Title')}\n"
                   f"🏢 {app.get('company_name','Unknown')}  |  📍 {app.get('location','')}\n"
                   f"{icon} Status: {status}  |  📅 Applied: {applied_date}")
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, app.get('application_id'))
            self.apps_list.addItem(item)

    def load_saved_jobs(self):
        self.saved_list.clear()
        if not self.seeker_id:
            self.saved_list.addItem("Complete your profile to save jobs.")
            return
        saved = self.db.get_saved_jobs(self.seeker_id)
        if not saved:
            self.saved_list.addItem("No saved jobs yet. Click 'SAVE FOR LATER' on any job.")
            return
        for job in saved:
            saved_date = job.get('saved_date', '')
            if hasattr(saved_date, 'strftime'):
                saved_date = saved_date.strftime("%d %b %Y")
            text = (f"{job.get('title','Unknown')}\n"
                   f"🏢 {job.get('company_name','')}  |  📍 {job.get('location','')}\n"
                   f"💰 {self._salary_text(job)}  |  📅 Saved: {saved_date}")
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, job.get('job_id'))
            self.saved_list.addItem(item)

    def load_recommendations(self):
        self.rec_list.clear()
        if not self.seeker_id:
            self.rec_list.addItem("Complete your profile and add skills to get personalised recommendations.")
            return
    
        jobs = self.db.get_recommended_jobs(self.seeker_id)
    
        if not jobs:
            self.rec_list.addItem("No recommendations yet. Update your profile with more skills to get matched jobs.")
            return
    
        for job in jobs:
            score = job.get('_score', 0)
            matched_skills = job.get('_matched_skills', [])
        
        # Determine match percentage and icon
        if score >= 80:
            match_icon = "🏆"
            match_text = "Excellent Match"
            match_color = "#2E7D32"
        elif score >= 60:
            match_icon = "🎯"
            match_text = "Good Match"
            match_color = "#FCA311"
        elif score >= 40:
            match_icon = "📌"
            match_text = "Fair Match"
            match_color = "#0077B6"
        else:
            match_icon = "💡"
            match_text = "Possible Match"
            match_color = "#14213D"
        
        # Show matched skills if any
        skills_text = ""
        if matched_skills:
            skills_text = f"\n✨ Matches: {', '.join(matched_skills[:3])}"
        
        salary = self._salary_text(job)
        job_type = job.get('job_type', '')
        
        text = (f"{match_icon} {job.get('title', 'Unknown')}  –  {match_text} ({score}%)\n"
               f"🏢 {job.get('company_name', '')}  |  📍 {job.get('location', '')}\n"
               f"💰 {salary}  |  📌 {job_type}{skills_text}")
        
        item = QListWidgetItem(text)
        item.setData(Qt.UserRole, job.get('job_id'))
        
        # Color code based on match percentage
        if score >= 80:
            item.setForeground(QColor("#2E7D32"))
        elif score >= 60:
            item.setForeground(QColor("#FCA311"))
        else:
            item.setForeground(QColor("#14213D"))
        
        self.rec_list.addItem(item)

    def _check_profile(self):
        if not self.seeker_id:
            self.seeker_id = self.db.get_seeker_id(self.user_id)
        if not self.seeker_id:
            reply = QMessageBox.question(
                self, "Profile Required",
                "You need to complete your profile before applying.\nOpen profile now?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.open_profile()
            return False
        return True

    def apply_job(self):
        if not self._check_profile():
            return
        current = self.jobs_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select a job first.")
            return
        self._do_apply(current.data(Qt.UserRole))

    def apply_saved_job(self):
        if not self._check_profile():
            return
        current = self.saved_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select a saved job first.")
            return
        self._do_apply(current.data(Qt.UserRole))

    def apply_recommended(self):
        if not self._check_profile():
            return
        current = self.rec_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select a recommended job first.")
            return
        self._do_apply(current.data(Qt.UserRole))

    def _do_apply(self, job_id):
        job = self.db.get_job_details(job_id)
        title = job.get('title', 'this job') if job else 'this job'

        dialog = QDialog(self)
        dialog.setWindowTitle(f"Apply – {title}")
        dialog.setMinimumSize(480, 340)
        dialog.setStyleSheet(f"background-color:{COLORS['background']};")
        lay = QVBoxLayout(dialog)
        lay.setSpacing(12)
        lay.setContentsMargins(24, 24, 24, 24)

        hdr = QLabel(f"📝  Applying for: <b>{title}</b>")
        hdr.setStyleSheet(f"color:{COLORS['primary']};font-size:14px;")
        hdr.setWordWrap(True)
        lay.addWidget(hdr)

        lay.addWidget(QLabel("Cover Letter (optional):"))
        cl_input = QTextEdit()
        cl_input.setPlaceholderText("Write a brief cover letter explaining why you're a great fit…")
        cl_input.setStyleSheet("padding:10px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;")
        lay.addWidget(cl_input)

        btn_row = QHBoxLayout()
        submit_btn = QPushButton("📤 Submit Application")
        submit_btn.setFixedHeight(42)
        submit_btn.setCursor(Qt.PointingHandCursor)
        submit_btn.setStyleSheet(
            f"background-color:{COLORS['success']};color:white;"
            f"border-radius:9px;font-weight:bold;font-size:13px;"
        )

        def _submit():
            cover = cl_input.toPlainText().strip()
            if self.db.apply_for_job(job_id, self.seeker_id, cover):
                QMessageBox.information(dialog, "✅ Success", "Application submitted successfully!")
                dialog.accept()
                self.load_applications()
                self.tabs.setCurrentIndex(1)
            else:
                QMessageBox.warning(dialog, "Already Applied", "You have already applied for this job.")

        submit_btn.clicked.connect(_submit)
        btn_row.addWidget(submit_btn)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(42)
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet(
            f"background-color:{COLORS['error']};color:white;"
            f"border-radius:9px;font-weight:bold;"
        )
        cancel_btn.clicked.connect(dialog.reject)
        btn_row.addWidget(cancel_btn)
        lay.addLayout(btn_row)
        dialog.exec_()

    def save_current_job(self):
        if not self._check_profile():
            return
        current = self.jobs_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select a job first.")
            return
        if self.db.save_job(current.data(Qt.UserRole), self.seeker_id):
            QMessageBox.information(self, "✅ Saved", "Job saved successfully!")
            self.load_saved_jobs()
            self.tabs.setCurrentIndex(2)
        else:
            QMessageBox.warning(self, "Already Saved", "This job is already in your saved list.")

    def unsave_job(self):
        current = self.saved_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select a saved job to remove.")
            return
        if self.db.unsave_job(current.data(Qt.UserRole), self.seeker_id):
            QMessageBox.information(self, "Removed", "Job removed from saved list.")
            self.load_saved_jobs()

    def open_profile(self):
        try:
            from profile_window import ProfileWindow
            self.profile_win = ProfileWindow(self.db, self.user_id)
            self.profile_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to open profile: {e}")

    def open_messages(self):
        try:
            self.messages_win = MessagesWindow(self.db, self.user_id)
            self.messages_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to open messages: {e}")

    def open_interviews(self):
        try:
            self.interview_win = InterviewWindow(self.db, self.user_id, 'seeker')
            self.interview_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to open interviews: {e}")

    def rate_employer(self):
        current = self.apps_list.currentItem()
        if not current or not current.data(Qt.UserRole):
            QMessageBox.warning(self, "Error", "Please select an application to rate.")
            return
        try:
            self.ratings_win = RatingsWindow(
                self.db, self.user_id, 'seeker',
                application_id=current.data(Qt.UserRole)
            )
            self.ratings_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to open ratings: {e}")

    def logout(self):
        self.close()
        from login_window import LoginWindow
        self.login_win = LoginWindow()
        self.login_win.show()

    @staticmethod
    def _list_widget():
        lw = QListWidget()
        lw.setStyleSheet(f"""
            QListWidget {{
                background-color: {COLORS['card']};
                border-radius: 10px;
                padding: 8px;
            }}
            QListWidget::item {{
                background-color: white;
                margin: 4px;
                padding: 12px;
                border-radius: 8px;
                border-left: 4px solid {COLORS['accent']};
            }}
            QListWidget::item:selected {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        return lw

    @staticmethod
    def _salary_text(job):
        lo, hi = job.get('salary_min'), job.get('salary_max')
        if lo and hi:
            return f"${lo:,.0f} – ${hi:,.0f}"
        if lo:
            return f"From ${lo:,.0f}"
        return "Salary not specified"

    @staticmethod
    def _job_text(job):
        featured = "⭐ " if job.get('is_featured') else ""
        lo, hi = job.get('salary_min'), job.get('salary_max')
        salary = f"${lo:,.0f} – ${hi:,.0f}" if lo and hi else "Salary not specified"
        desc = str(job.get('description', ''))[:100]
        job_type = job.get('job_type', '')
        return (f"{featured}{job.get('title', 'Unknown Title')}\n"
               f"🏢 {job.get('company_name','')}  |  📍 {job.get('location','')}  |  💰 {salary}  |  📌 {job_type}\n"
               f"📝 {desc}…")