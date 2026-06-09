
# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from interview_window import InterviewWindow
# from messages_window import MessagesWindow
# from analytics_window import AnalyticsWindow
# from ratings_window import RatingsWindow
# from profile_window import EmployerProfileWindow
# import shutil
# import os

# class EmployerDashboard(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.employer_id = self.db.get_employer_id(user_id)
        
#         self.setWindowTitle("Employer Dashboard")
#         self.setMinimumSize(1000, 700)
#         self.resize(1200, 850)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_company_profile()
#         self.load_my_jobs()
#         self.load_applications()
#         self.load_notifications()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 1200) // 2
#         y = (screen.height() - 850) // 2
#         self.setGeometry(x, y, 1200, 850)
    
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
        
#         title = QLabel("🏢 EMPLOYER DASHBOARD")
#         title.setFont(QFont("Arial", 20, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         # Header Buttons
#         profile_btn = QPushButton("👤 COMPANY PROFILE")
#         profile_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         profile_btn.clicked.connect(self.open_company_profile)
#         header_layout.addWidget(profile_btn)
        
#         analytics_btn = QPushButton("📊 ANALYTICS")
#         analytics_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         analytics_btn.clicked.connect(self.open_analytics)
#         header_layout.addWidget(analytics_btn)
        
#         messages_btn = QPushButton("💬 MESSAGES")
#         messages_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         messages_btn.clicked.connect(self.open_messages)
#         header_layout.addWidget(messages_btn)
        
#         logout_btn = QPushButton("LOGOUT")
#         logout_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         logout_btn.clicked.connect(self.logout)
#         header_layout.addWidget(logout_btn)
        
#         content_layout.addWidget(header)
        
#         # Stats Cards Row
#         stats_frame = QFrame()
#         stats_layout = QHBoxLayout(stats_frame)
#         stats_layout.setSpacing(15)
        
#         self.jobs_card = self.create_stat_card("Total Jobs", "0")
#         stats_layout.addWidget(self.jobs_card)
        
#         self.apps_card = self.create_stat_card("Applications", "0")
#         stats_layout.addWidget(self.apps_card)
        
#         self.shortlisted_card = self.create_stat_card("Shortlisted", "0")
#         stats_layout.addWidget(self.shortlisted_card)
        
#         self.hired_card = self.create_stat_card("Total Hired", "0")
#         stats_layout.addWidget(self.hired_card)
        
#         content_layout.addWidget(stats_frame)
        
#         # Company Profile Section
#         profile_group = QGroupBox("Company Profile")
#         profile_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#             QGroupBox::title {{
#                 subcontrol-origin: margin;
#                 left: 20px;
#                 padding: 0 5px 0 5px;
#             }}
#         """)
#         profile_layout = QGridLayout(profile_group)
#         profile_layout.setSpacing(10)
#         profile_layout.setContentsMargins(15, 20, 15, 15)
        
#         # Row 0: Company Name
#         profile_layout.addWidget(QLabel("Company Name:"), 0, 0)
#         self.company_name_input = QLineEdit()
#         self.company_name_input.setPlaceholderText("Company Name")
#         self.company_name_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.company_name_input, 0, 1, 1, 3)
        
#         # Row 1: Industry
#         profile_layout.addWidget(QLabel("Industry:"), 1, 0)
#         self.industry_input = QLineEdit()
#         self.industry_input.setPlaceholderText("Industry")
#         self.industry_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.industry_input, 1, 1, 1, 3)
        
#         # Row 2: Location & Phone
#         profile_layout.addWidget(QLabel("Location:"), 2, 0)
#         self.location_input = QLineEdit()
#         self.location_input.setPlaceholderText("City, State")
#         self.location_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.location_input, 2, 1)
        
#         profile_layout.addWidget(QLabel("Phone:"), 2, 2)
#         self.phone_input = QLineEdit()
#         self.phone_input.setPlaceholderText("Contact Phone")
#         self.phone_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.phone_input, 2, 3)
        
#         # Row 3: Website & Company Size
#         profile_layout.addWidget(QLabel("Website:"), 3, 0)
#         self.website_input = QLineEdit()
#         self.website_input.setPlaceholderText("https://www.company.com")
#         self.website_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.website_input, 3, 1)
        
#         profile_layout.addWidget(QLabel("Company Size:"), 3, 2)
#         self.company_size_input = QComboBox()
#         self.company_size_input.addItems(["1-10", "11-50", "51-200", "201-500", "500+"])
#         self.company_size_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.company_size_input, 3, 3)
        
#         # Row 4: Founded Year & Logo
#         profile_layout.addWidget(QLabel("Founded Year:"), 4, 0)
#         self.founded_year_input = QLineEdit()
#         self.founded_year_input.setPlaceholderText("e.g., 2010")
#         self.founded_year_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.founded_year_input, 4, 1)
        
#         profile_layout.addWidget(QLabel("Logo URL:"), 4, 2)
#         self.logo_input = QLineEdit()
#         self.logo_input.setPlaceholderText("Logo Path/URL")
#         self.logo_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.logo_input, 4, 3)
        
#         # Row 5: Social Media
#         profile_layout.addWidget(QLabel("Twitter:"), 5, 0)
#         self.twitter_input = QLineEdit()
#         self.twitter_input.setPlaceholderText("Twitter URL")
#         self.twitter_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.twitter_input, 5, 1)
        
#         profile_layout.addWidget(QLabel("LinkedIn:"), 5, 2)
#         self.linkedin_input = QLineEdit()
#         self.linkedin_input.setPlaceholderText("LinkedIn URL")
#         self.linkedin_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.linkedin_input, 5, 3)
        
#         # Row 6: Description
#         profile_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.desc_input = QTextEdit()
#         self.desc_input.setPlaceholderText("Company Description")
#         self.desc_input.setMinimumHeight(60)
#         self.desc_input.setMaximumHeight(80)
#         profile_layout.addWidget(self.desc_input, 6, 1, 1, 3)
        
#         # Row 7: Update Button
#         update_btn = QPushButton("UPDATE COMPANY PROFILE")
#         update_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 10px; border-radius: 8px; font-weight: bold;")
#         update_btn.clicked.connect(self.update_company_profile)
#         profile_layout.addWidget(update_btn, 7, 0, 1, 4)
        
#         content_layout.addWidget(profile_group)
        
#         # Post Job Section
#         post_group = QGroupBox("Post New Job")
#         post_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#         """)
#         post_layout = QGridLayout(post_group)
#         post_layout.setSpacing(10)
#         post_layout.setContentsMargins(15, 20, 15, 15)
        
#         # Job Title
#         post_layout.addWidget(QLabel("Job Title:"), 0, 0)
#         self.job_title = QLineEdit()
#         self.job_title.setPlaceholderText("Job Title")
#         post_layout.addWidget(self.job_title, 0, 1, 1, 3)
        
#         # Location
#         post_layout.addWidget(QLabel("Location:"), 1, 0)
#         self.job_location = QLineEdit()
#         self.job_location.setPlaceholderText("Location")
#         post_layout.addWidget(self.job_location, 1, 1, 1, 3)
        
#         # Salary Range
#         post_layout.addWidget(QLabel("Min Salary:"), 2, 0)
#         self.salary_min = QLineEdit()
#         self.salary_min.setPlaceholderText("Min Salary")
#         post_layout.addWidget(self.salary_min, 2, 1)
        
#         post_layout.addWidget(QLabel("Max Salary:"), 2, 2)
#         self.salary_max = QLineEdit()
#         self.salary_max.setPlaceholderText("Max Salary")
#         post_layout.addWidget(self.salary_max, 2, 3)
        
#         # Job Type & Experience
#         post_layout.addWidget(QLabel("Job Type:"), 3, 0)
#         self.job_type = QComboBox()
#         self.job_type.addItems(["Full-time", "Part-time", "Contract", "Remote", "Internship"])
#         post_layout.addWidget(self.job_type, 3, 1)
        
#         post_layout.addWidget(QLabel("Experience Required:"), 3, 2)
#         self.exp_required = QLineEdit()
#         self.exp_required.setPlaceholderText("e.g., 2+ years")
#         post_layout.addWidget(self.exp_required, 3, 3)
        
#         # Category
#         post_layout.addWidget(QLabel("Category:"), 4, 0)
#         self.category = QLineEdit()
#         self.category.setPlaceholderText("e.g., Engineering, Marketing, Sales")
#         post_layout.addWidget(self.category, 4, 1, 1, 3)
        
#         # Featured Job
#         self.is_featured = QCheckBox("⭐ Featured Job (Paid Listing - More Visibility)")
#         post_layout.addWidget(self.is_featured, 5, 0, 1, 4)
        
#         # Description
#         post_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.job_desc = QTextEdit()
#         self.job_desc.setPlaceholderText("Job Description")
#         self.job_desc.setMinimumHeight(70)
#         self.job_desc.setMaximumHeight(80)
#         post_layout.addWidget(self.job_desc, 6, 1, 1, 3)
        
#         # Requirements
#         post_layout.addWidget(QLabel("Requirements:"), 7, 0)
#         self.job_req = QTextEdit()
#         self.job_req.setPlaceholderText("Requirements")
#         self.job_req.setMinimumHeight(70)
#         self.job_req.setMaximumHeight(80)
#         post_layout.addWidget(self.job_req, 7, 1, 1, 3)
        
#         # Skills Required
#         post_layout.addWidget(QLabel("Skills Required:"), 8, 0)
#         self.skills_required = QLineEdit()
#         self.skills_required.setPlaceholderText("Python, SQL, React, etc.")
#         post_layout.addWidget(self.skills_required, 8, 1, 1, 3)
        
#         # Post Button
#         post_btn = QPushButton("POST JOB")
#         post_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 12px; border-radius: 8px; font-weight: bold; font-size: 14px;")
#         post_btn.clicked.connect(self.post_job)
#         post_layout.addWidget(post_btn, 9, 0, 1, 4)
        
#         content_layout.addWidget(post_group)
        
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
        
#         # My Jobs Tab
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
        
#         edit_btn = QPushButton("✏️ Edit Selected Job")
#         edit_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 8px; border-radius: 8px;")
#         edit_btn.clicked.connect(self.edit_job)
#         jobs_btn_layout.addWidget(edit_btn)
        
#         close_btn = QPushButton("❌ Close Selected Job")
#         close_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px; border-radius: 8px;")
#         close_btn.clicked.connect(self.close_job)
#         jobs_btn_layout.addWidget(close_btn)
        
#         refresh_btn = QPushButton("🔄 Refresh")
#         refresh_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px; border-radius: 8px;")
#         refresh_btn.clicked.connect(self.load_my_jobs)
#         jobs_btn_layout.addWidget(refresh_btn)
        
#         jobs_layout.addLayout(jobs_btn_layout)
#         self.tabs.addTab(jobs_tab, "📋 My Jobs")
        
#         # Applications Tab
#         apps_tab = QWidget()
#         apps_layout = QVBoxLayout(apps_tab)
        
#         filter_frame = QFrame()
#         filter_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         filter_layout = QHBoxLayout(filter_frame)
        
#         filter_layout.addWidget(QLabel("Filter by Skill/Name/Exp/Cert:"))
#         self.skill_filter = QLineEdit()
#         self.skill_filter.setPlaceholderText("Enter skill, name, experience (e.g., 5 years), or certification...")
#         self.skill_filter.setStyleSheet("padding: 5px; border-radius: 5px; border: 1px solid #14213D;")
#         filter_layout.addWidget(self.skill_filter)
        
#         filter_btn = QPushButton("Apply Filter")
#         filter_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         filter_btn.clicked.connect(self.filter_applications)
#         filter_layout.addWidget(filter_btn)
        
#         clear_filter_btn = QPushButton("Clear")
#         clear_filter_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         clear_filter_btn.clicked.connect(self.clear_filter)
#         filter_layout.addWidget(clear_filter_btn)
        
#         apps_layout.addWidget(filter_frame)
        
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
#         apps_btn_layout.setSpacing(8)
        
#         download_btn = QPushButton("📥 Download Resume")
#         download_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 6px 12px; border-radius: 8px;")
#         download_btn.clicked.connect(self.download_resume)
#         apps_btn_layout.addWidget(download_btn)
        
#         interview_btn = QPushButton("📅 Schedule Interview")
#         interview_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 6px 12px; border-radius: 8px;")
#         interview_btn.clicked.connect(self.schedule_interview)
#         apps_btn_layout.addWidget(interview_btn)
        
#         rate_btn = QPushButton("⭐ Rate Candidate")
#         rate_btn.setStyleSheet(f"background-color: {COLORS['warning']}; color: {COLORS['primary']}; padding: 6px 12px; border-radius: 8px;")
#         rate_btn.clicked.connect(self.rate_candidate)
#         apps_btn_layout.addWidget(rate_btn)
        
#         self.status_combo = QComboBox()
#         self.status_combo.addItems(["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"])
#         self.status_combo.setCurrentIndex(0)
#         apps_btn_layout.addWidget(QLabel("Update Status:"))
#         apps_btn_layout.addWidget(self.status_combo)
        
#         update_status_btn = QPushButton("Update")
#         update_status_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 6px 15px; border-radius: 8px;")
#         update_status_btn.clicked.connect(self.update_status)
#         apps_btn_layout.addWidget(update_status_btn)
        
#         apps_layout.addLayout(apps_btn_layout)
#         self.tabs.addTab(apps_tab, "📌 Applications")
        
#         # Interviews Tab
#         interviews_tab = QWidget()
#         interviews_layout = QVBoxLayout(interviews_tab)
        
#         view_interviews_btn = QPushButton("📅 View All Interviews")
#         view_interviews_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 15px; border-radius: 8px; font-size: 14px;")
#         view_interviews_btn.clicked.connect(self.view_interviews)
#         interviews_layout.addWidget(view_interviews_btn)
        
#         self.tabs.addTab(interviews_tab, "📅 Interviews")
        
#         content_layout.addWidget(self.tabs)
#         content_layout.addStretch()
        
#         scroll.setWidget(content_widget)
#         main_layout.addWidget(scroll)
    
#     def create_stat_card(self, label, value):
#         card = QFrame()
#         card.setMinimumWidth(130)
#         card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: white;
#                 border-radius: 12px;
#             }}
#         """)
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(15, 12, 15, 12)
        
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
    
#     def load_company_profile(self):
#         company = self.db.get_employer_profile(self.user_id)
#         if company:
#             self.company_name_input.setText(company.get('company_name', ''))
#             self.industry_input.setText(company.get('industry', ''))
#             self.location_input.setText(company.get('location', ''))
#             self.phone_input.setText(company.get('contact_phone', ''))
#             self.website_input.setText(company.get('website_url', ''))
#             self.logo_input.setText(company.get('logo_path', ''))
#             self.desc_input.setText(company.get('company_description', ''))
#             self.twitter_input.setText(company.get('twitter_url', ''))
#             self.linkedin_input.setText(company.get('linkedin_url', ''))
            
#             size = company.get('company_size', '')
#             idx = self.company_size_input.findText(size)
#             if idx >= 0:
#                 self.company_size_input.setCurrentIndex(idx)
            
#             founded = company.get('founded_year', '')
#             if founded:
#                 self.founded_year_input.setText(str(founded))
    
#     def update_company_profile(self):
#         success = self.db.update_employer_profile(
#             self.employer_id,
#             self.company_name_input.text(),
#             self.industry_input.text(),
#             self.location_input.text(),
#             self.phone_input.text(),
#             self.website_input.text(),
#             self.company_size_input.currentText(),
#             self.founded_year_input.text() if self.founded_year_input.text() else None,
#             self.desc_input.toPlainText(),
#             self.logo_input.text(),
#             self.twitter_input.text(),
#             self.linkedin_input.text(),
#             ""
#         )
#         if success:
#             QMessageBox.information(self, "Success", "Company profile updated successfully!")
#             self.load_company_profile()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update profile")
    
#     def post_job(self):
#         title = self.job_title.text()
#         location = self.job_location.text()
#         desc = self.job_desc.toPlainText()
#         req = self.job_req.toPlainText()
    
#         if not title or not location or not desc or not req:
#             QMessageBox.warning(self, "Error", "Please fill all required fields")
#             return
    
#         try:
#             salary_min = int(self.salary_min.text()) if self.salary_min.text() else None
#             salary_max = int(self.salary_max.text()) if self.salary_max.text() else None
#         except ValueError:
#             QMessageBox.warning(self, "Error", "Salary must be numbers")
#             return
    
#         experience = self.exp_required.text() if hasattr(self, 'exp_required') else ""
#         category_text = self.category.text() if hasattr(self, 'category') else ""
#         skills = self.skills_required.text() if hasattr(self, 'skills_required') else ""
    
#         job_id = self.db.post_job(
#             self.employer_id, title, desc, req, location,
#             salary_min, salary_max, self.job_type.currentText(),
#             1 if self.is_featured.isChecked() else 0,
#             experience, "", category_text, skills
#         )
    
#         if job_id:
#             QMessageBox.information(self, "Success", "Job posted successfully!")
#             self.job_title.clear()
#             self.job_location.clear()
#             self.salary_min.clear()
#             self.salary_max.clear()
#             self.job_desc.clear()
#             self.job_req.clear()
#             if hasattr(self, 'exp_required'):
#                 self.exp_required.clear()
#             if hasattr(self, 'category'):
#                 self.category.clear()
#             if hasattr(self, 'skills_required'):
#                 self.skills_required.clear()
#             self.is_featured.setChecked(False)
#             self.load_my_jobs()
#             self.update_stats()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to post job")
    
#     def load_my_jobs(self):
#         self.jobs_list.clear()
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         for job in jobs:
#             featured = "⭐ " if job['is_featured'] else ""
#             status = "Active" if job['is_active'] else "Closed"
#             text = f"{featured}{job['title']} - {job['location']} | {status} | Apps: {job.get('total_applications', 0)}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job)
#             self.jobs_list.addItem(item)
#         self.update_stats()
    
#     def load_applications(self):
#         """Load all applications"""
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
        
#         if not apps:
#             self.apps_list.addItem("No applications received yet.")
#             self.apps_card.layout().itemAt(0).widget().setText("0")
#             self.shortlisted_card.layout().itemAt(0).widget().setText("0")
#             self.hired_card.layout().itemAt(0).widget().setText("0")
#             return
        
#         # Update stats
#         self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         hired = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Hired')
#         self.hired_card.layout().itemAt(0).widget().setText(str(hired))
        
#         for app in apps:
#             status = app.get('app_status', app.get('status', 'Applied'))
#             app_skills = app.get('skills', '')
#             if app_skills is None:
#                 app_skills = 'No skills listed'
            
#             if len(str(app_skills)) > 50:
#                 app_skills = str(app_skills)[:50] + "..."
            
#             # Get experience for display
#             seeker_id = app.get('seeker_id')
#             experience_years = 0
#             certifications = ''
#             if seeker_id:
#                 try:
#                     cursor = self.db.conn.cursor()
#                     cursor.execute("SELECT experience_years, certifications FROM job_seekers WHERE seeker_id = %s", (seeker_id,))
#                     seeker_data = cursor.fetchone()
#                     cursor.close()
#                     if seeker_data:
#                         experience_years = seeker_data.get('experience_years', 0)
#                         certifications = seeker_data.get('certifications', '')
#                 except:
#                     pass
            
#             exp_display = f" | Exp: {experience_years} yrs" if experience_years > 0 else ""
#             cert_display = f" | Cert: {certifications[:30]}..." if certifications and len(certifications) > 30 else (f" | Cert: {certifications}" if certifications else "")
            
#             text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']}{exp_display}{cert_display}\n📊 Status: {status} | Skills: {app_skills}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, app)
#             self.apps_list.addItem(item)
    
#     def filter_applications(self):
#         """Filter applications by skill, name, job title, experience, or certifications"""
#         search_term = self.skill_filter.text().strip().lower()
        
#         if not search_term:
#             self.load_applications()
#             return
        
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
        
#         if not apps:
#             self.apps_list.addItem("No applications to filter.")
#             return
        
#         filtered_count = 0
#         for app in apps:
#             # Get basic fields
#             app_skills = app.get('skills', '')
#             if app_skills is None:
#                 app_skills = ''
#             app_skills_lower = app_skills.lower()
            
#             first_name = app.get('first_name', '').lower()
#             last_name = app.get('last_name', '').lower()
#             job_title = app.get('title', '').lower()
#             email = app.get('email', '').lower()
            
#             # Get experience and certifications from seeker profile
#             seeker_id = app.get('seeker_id')
#             experience_years = 0
#             certifications = ''
            
#             if seeker_id:
#                 try:
#                     cursor = self.db.conn.cursor()
#                     cursor.execute("SELECT experience_years, certifications FROM job_seekers WHERE seeker_id = %s", (seeker_id,))
#                     seeker_data = cursor.fetchone()
#                     cursor.close()
#                     if seeker_data:
#                         experience_years = seeker_data.get('experience_years', 0)
#                         certifications = seeker_data.get('certifications', '')
#                         if certifications is None:
#                             certifications = ''
#                 except Exception as e:
#                     print(f"Error fetching seeker data: {e}")
            
#             # Convert experience to string for searching
#             experience_str = f"{experience_years} year" + ("s" if experience_years != 1 else "")
#             experience_str_alt = f"{int(experience_years)} years" if experience_years > 0 else ""
            
#             certifications_lower = certifications.lower() if certifications else ''
            
#             # Check if search term matches ANY field
#             match_found = False
            
#             # Check skills
#             if search_term in app_skills_lower:
#                 match_found = True
            
#             # Check name
#             if not match_found and (search_term in first_name or search_term in last_name):
#                 match_found = True
            
#             # Check job title
#             if not match_found and search_term in job_title:
#                 match_found = True
            
#             # Check email
#             if not match_found and search_term in email:
#                 match_found = True
            
#             # Check experience (handle different formats)
#             if not match_found:
#                 # Check for "5 years", "5 year", "5 yrs"
#                 if search_term in experience_str or search_term in experience_str_alt:
#                     match_found = True
#                 # Check for exact number match (e.g., "5")
#                 elif search_term.isdigit() and int(search_term) == experience_years:
#                     match_found = True
            
#             # Check certifications
#             if not match_found and certifications_lower and search_term in certifications_lower:
#                 match_found = True
            
#             if match_found:
#                 status = app.get('app_status', app.get('status', 'Applied'))
#                 display_skills = app_skills if app_skills else 'No skills listed'
#                 if len(display_skills) > 50:
#                     display_skills = display_skills[:50] + "..."
                
#                 # Show experience and certifications in the list item
#                 exp_display = f" | Exp: {experience_years} yrs" if experience_years > 0 else ""
#                 cert_display = f" | Cert: {certifications[:30]}..." if certifications and len(certifications) > 30 else (f" | Cert: {certifications}" if certifications else "")
                
#                 text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']}{exp_display}{cert_display}\n📊 Status: {status} | Skills: {display_skills}"
#                 item = QListWidgetItem(text)
#                 item.setData(Qt.UserRole, app)
#                 self.apps_list.addItem(item)
#                 filtered_count += 1
        
#         if filtered_count == 0:
#             self.apps_list.addItem(f"No applications found matching '{search_term}'")
    
#     def clear_filter(self):
#         """Clear the filter and show all applications"""
#         self.skill_filter.clear()
#         self.load_applications()
#         QMessageBox.information(self, "Filter Cleared", "Showing all applications.")
    
#     def update_stats(self):
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         total_jobs = len(jobs)
#         self.jobs_card.layout().itemAt(0).widget().setText(str(total_jobs))
        
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         total_apps = len(apps)
#         self.apps_card.layout().itemAt(0).widget().setText(str(total_apps))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         hired = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Hired')
#         self.hired_card.layout().itemAt(0).widget().setText(str(hired))
    
#     def edit_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Cannot edit a closed job")
#             return
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Edit Job")
#         dialog.resize(500, 400)
#         layout = QVBoxLayout(dialog)
        
#         title_input = QLineEdit(job['title'])
#         location_input = QLineEdit(job['location'])
#         desc_input = QTextEdit(job['description'])
#         req_input = QTextEdit(job['requirements'])
        
#         layout.addWidget(QLabel("Title:"))
#         layout.addWidget(title_input)
#         layout.addWidget(QLabel("Location:"))
#         layout.addWidget(location_input)
#         layout.addWidget(QLabel("Description:"))
#         layout.addWidget(desc_input)
#         layout.addWidget(QLabel("Requirements:"))
#         layout.addWidget(req_input)
        
#         def save():
#             self.db.update_job(job['job_id'], title_input.text(), desc_input.toPlainText(), 
#                               req_input.toPlainText(), location_input.text())
#             dialog.accept()
#             self.load_my_jobs()
        
#         save_btn = QPushButton("Save")
#         save_btn.clicked.connect(save)
#         layout.addWidget(save_btn)
        
#         dialog.exec_()
    
#     def close_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Job already closed")
#             return
        
#         reply = QMessageBox.question(self, "Confirm", "Close this job?", QMessageBox.Yes | QMessageBox.No)
#         if reply == QMessageBox.Yes:
#             if self.db.close_job(job['job_id']):
#                 QMessageBox.information(self, "Success", "Job closed")
#                 self.load_my_jobs()
#             else:
#                 QMessageBox.warning(self, "Error", "Failed to close job")
    
#     def update_status(self):
#         """Update application status"""
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         new_status = self.status_combo.currentText()
        
#         if self.db.update_application_status(app['application_id'], new_status):
#             QMessageBox.information(self, "Success", f"Status updated to {new_status}")
#             self.load_applications()
#             # Clear filter after update
#             self.skill_filter.clear()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update status")
    
#     def download_resume(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         resume_info = self.db.download_resume(app['application_id'], self.employer_id)
        
#         if resume_info and resume_info.get('resume_path') and os.path.exists(resume_info['resume_path']):
#             save_path, _ = QFileDialog.getSaveFileName(self, "Save Resume", 
#                 f"{resume_info['first_name']}_{resume_info['last_name']}_resume.pdf")
#             if save_path:
#                 shutil.copy(resume_info['resume_path'], save_path)
#                 QMessageBox.information(self, "Success", "Resume downloaded!")
#         else:
#             QMessageBox.warning(self, "Error", "Resume not available")
    
#     def schedule_interview(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Schedule Interview")
#         dialog.resize(450, 500)
#         layout = QVBoxLayout(dialog)
        
#         layout.addWidget(QLabel(f"Candidate: {app['first_name']} {app['last_name']}"))
#         layout.addWidget(QLabel(f"Job: {app['title']}"))
        
#         date_edit = QDateEdit()
#         date_edit.setCalendarPopup(True)
#         date_edit.setDate(QDate.currentDate().addDays(3))
#         layout.addWidget(QLabel("Date:"))
#         layout.addWidget(date_edit)
        
#         time_edit = QTimeEdit()
#         time_edit.setTime(QTime(10, 0))
#         layout.addWidget(QLabel("Time:"))
#         layout.addWidget(time_edit)
        
#         type_combo = QComboBox()
#         type_combo.addItems(["Online", "In-person", "Phone"])
#         layout.addWidget(QLabel("Interview Type:"))
#         layout.addWidget(type_combo)
        
#         link_input = QLineEdit()
#         link_input.setPlaceholderText("Meeting link (for online)")
#         layout.addWidget(link_input)
        
#         location_input = QLineEdit()
#         location_input.setPlaceholderText("Address (for in-person)")
#         layout.addWidget(location_input)
        
#         interviewer_input = QLineEdit()
#         layout.addWidget(interviewer_input)
        
#         def schedule():
#             interview_id = self.db.schedule_interview(
#                 app['application_id'],
#                 date_edit.date().toString("yyyy-MM-dd"),
#                 time_edit.time().toString("HH:mm:ss"),
#                 60, type_combo.currentText(), link_input.text(),
#                 location_input.text(), interviewer_input.text()
#             )
#             if interview_id:
#                 QMessageBox.information(dialog, "Success", "Interview scheduled!")
#                 dialog.accept()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to schedule")
        
#         schedule_btn = QPushButton("Schedule Interview")
#         schedule_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 10px; border-radius: 8px;")
#         schedule_btn.clicked.connect(schedule)
#         layout.addWidget(schedule_btn)
        
#         dialog.exec_()
    
#     # ============ FIXED RATE CANDIDATE METHOD ============
#     def rate_candidate(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         # Get seeker user_id safely
#         seeker_user_id = app.get('seeker_user_id', app.get('user_id'))
        
#         if not seeker_user_id:
#             # Try to get from database
#             try:
#                 cursor = self.db.conn.cursor()
#                 cursor.execute("""
#                     SELECT u.user_id 
#                     FROM applications a
#                     JOIN job_seekers js ON a.seeker_id = js.seeker_id
#                     JOIN users u ON js.user_id = u.user_id
#                     WHERE a.application_id = %s
#                 """, (app['application_id'],))
#                 result = cursor.fetchone()
#                 cursor.close()
#                 if result:
#                     seeker_user_id = result['user_id']
#             except Exception as e:
#                 print(f"Error getting user_id: {e}")
        
#         if not seeker_user_id:
#             QMessageBox.warning(self, "Error", "Could not find candidate user information")
#             return
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Rate Candidate")
#         dialog.setFixedSize(450, 450)
#         dialog.setStyleSheet(f"background-color: {COLORS['background']};")
#         layout = QVBoxLayout(dialog)
#         layout.setSpacing(15)
#         layout.setContentsMargins(25, 25, 25, 25)
        
#         # Candidate info
#         info_label = QLabel(f"Rate {app.get('first_name', '')} {app.get('last_name', '')}")
#         info_label.setFont(QFont("Arial", 14, QFont.Bold))
#         info_label.setStyleSheet(f"color: {COLORS['primary']};")
#         info_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(info_label)
        
#         job_label = QLabel(f"Position: {app.get('title', 'Unknown')}")
#         job_label.setStyleSheet(f"color: {COLORS['text']};")
#         job_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(job_label)
        
#         layout.addSpacing(10)
        
#         # Rating stars
#         rating_label = QLabel("Your Rating:")
#         rating_label.setStyleSheet(f"color: {COLORS['text']}; font-weight: bold;")
#         layout.addWidget(rating_label)
        
#         rating_group = QButtonGroup()
#         rating_layout = QHBoxLayout()
#         star_buttons = []
        
#         for i in range(1, 6):
#             btn = QPushButton("☆")
#             btn.setFixedSize(50, 50)
#             btn.setFont(QFont("Arial", 20))
#             btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['background']};
#                     border: 2px solid {COLORS['secondary']};
#                     border-radius: 25px;
#                 }}
#                 QPushButton:checked {{
#                     background-color: {COLORS['accent']};
#                     color: {COLORS['primary']};
#                 }}
#             """)
#             btn.setCheckable(True)
#             rating_group.addButton(btn, i)
#             rating_layout.addWidget(btn)
#             star_buttons.append(btn)
        
#         rating_layout.addStretch()
#         layout.addLayout(rating_layout)
        
#         # Feedback
#         feedback_label = QLabel("Your Feedback:")
#         feedback_label.setStyleSheet(f"color: {COLORS['text']}; font-weight: bold; margin-top: 10px;")
#         layout.addWidget(feedback_label)
        
#         feedback_input = QTextEdit()
#         feedback_input.setPlaceholderText("Share your feedback about this candidate...")
#         feedback_input.setMaximumHeight(100)
#         feedback_input.setStyleSheet("""
#             QTextEdit {
#                 background-color: white;
#                 border-radius: 8px;
#                 padding: 8px;
#                 border: 1px solid #14213D;
#             }
#         """)
#         layout.addWidget(feedback_input)
        
#         # Buttons
#         btn_layout = QHBoxLayout()
        
#         def submit():
#             selected_btn = rating_group.checkedButton()
#             if not selected_btn:
#                 QMessageBox.warning(dialog, "Error", "Please select a rating")
#                 return
            
#             rating_value = rating_group.id(selected_btn)
#             feedback = feedback_input.toPlainText()
            
#             if not feedback:
#                 QMessageBox.warning(dialog, "Error", "Please write feedback")
#                 return
            
#             # Add rating
#             success = self.db.add_rating(
#                 self.user_id, 
#                 seeker_user_id, 
#                 rating_value, 
#                 feedback, 
#                 'employer_to_seeker', 
#                 app['application_id']
#             )
            
#             if success:
#                 QMessageBox.information(dialog, "Success", "Rating submitted successfully!")
#                 dialog.accept()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to submit rating")
        
#         submit_btn = QPushButton("Submit Rating")
#         submit_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#                 padding: 12px;
#                 border-radius: 8px;
#                 font-weight: bold;
#             }}
#         """)
#         submit_btn.clicked.connect(submit)
#         btn_layout.addWidget(submit_btn)
        
#         cancel_btn = QPushButton("Cancel")
#         cancel_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 12px;
#                 border-radius: 8px;
#             }}
#         """)
#         cancel_btn.clicked.connect(dialog.reject)
#         btn_layout.addWidget(cancel_btn)
        
#         layout.addLayout(btn_layout)
        
#         dialog.exec_()
    
#     # ============ WINDOW OPENING METHODS ============
#     def open_company_profile(self):
#         try:
#             self.profile_win = EmployerProfileWindow(self.db, self.user_id)
#             self.profile_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open profile: {str(err)}")
    
#     def open_analytics(self):
#         try:
#             self.analytics_win = AnalyticsWindow(self.db, self.employer_id)
#             self.analytics_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open analytics: {str(err)}")
    
#     def open_messages(self):
#         try:
#             self.messages_win = MessagesWindow(self.db, self.user_id)
#             self.messages_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open messages: {str(err)}")
    
#     def view_interviews(self):
#         try:
#             self.interview_win = InterviewWindow(self.db, self.user_id, 'employer')
#             self.interview_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open interviews: {str(err)}")
    
#     def load_notifications(self):
#         try:
#             notifications = self.db.get_notifications(self.user_id, unread_only=True)
#             if notifications:
#                 for notif in notifications[:3]:
#                     QMessageBox.information(self, notif['title'], notif['message'])
#                     self.db.mark_notification_read(notif['notification_id'])
#         except Exception as err:
#             print(f"Notifications error: {err}")
    
#     def logout(self):
#         self.close()
#         from login_window import LoginWindow
#         self.login = LoginWindow()
#         self.login.show()


# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from interview_window import InterviewWindow
# from messages_window import MessagesWindow
# from analytics_window import AnalyticsWindow
# from ratings_window import RatingsWindow
# from profile_window import EmployerProfileWindow  # Fixed import
# import shutil
# import os

# class EmployerDashboard(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.employer_id = self.db.get_employer_id(user_id)
        
#         self.setWindowTitle("Employer Dashboard")
#         self.setFixedSize(1200, 850)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_company_profile()
#         self.load_my_jobs()
#         self.load_applications()
#         self.load_notifications()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 1200) // 2
#         y = (screen.height() - 850) // 2
#         self.setGeometry(x, y, 1200, 850)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         main_layout = QVBoxLayout(central)
#         main_layout.setSpacing(15)
#         main_layout.setContentsMargins(30, 30, 30, 30)
        
#         # Header
#         header = QFrame()
#         header.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['primary']};
#                 border-radius: 15px;
#             }}
#         """)
#         header.setFixedHeight(70)
#         header_layout = QHBoxLayout(header)
        
#         title = QLabel("🏢 EMPLOYER DASHBOARD")
#         title.setFont(QFont("Arial", 20, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         # Header Buttons
#         profile_btn = QPushButton("👤 COMPANY PROFILE")
#         profile_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         profile_btn.clicked.connect(self.open_company_profile)
#         header_layout.addWidget(profile_btn)
        
#         analytics_btn = QPushButton("📊 ANALYTICS")
#         analytics_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         analytics_btn.clicked.connect(self.open_analytics)
#         header_layout.addWidget(analytics_btn)
        
#         messages_btn = QPushButton("💬 MESSAGES")
#         messages_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         messages_btn.clicked.connect(self.open_messages)
#         header_layout.addWidget(messages_btn)
        
#         logout_btn = QPushButton("LOGOUT")
#         logout_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         logout_btn.clicked.connect(self.logout)
#         header_layout.addWidget(logout_btn)
        
#         main_layout.addWidget(header)
        
#         # Stats Cards Row
#         stats_frame = QFrame()
#         stats_layout = QHBoxLayout(stats_frame)
#         stats_layout.setSpacing(20)
        
#         self.jobs_card = self.create_stat_card("Total Jobs", "0")
#         stats_layout.addWidget(self.jobs_card)
        
#         self.apps_card = self.create_stat_card("Applications", "0")
#         stats_layout.addWidget(self.apps_card)
        
#         self.shortlisted_card = self.create_stat_card("Shortlisted", "0")
#         stats_layout.addWidget(self.shortlisted_card)
        
#         self.hired_card = self.create_stat_card("Total Hired", "0")
#         stats_layout.addWidget(self.hired_card)
        
#         main_layout.addWidget(stats_frame)
        
#         # Company Profile Section
#         profile_group = QGroupBox("Company Profile")
#         profile_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#             QGroupBox::title {{
#                 subcontrol-origin: margin;
#                 left: 20px;
#                 padding: 0 5px 0 5px;
#             }}
#         """)
#         profile_layout = QGridLayout(profile_group)
#         profile_layout.setSpacing(10)
        
#         # Row 0: Company Name
#         profile_layout.addWidget(QLabel("Company Name:"), 0, 0)
#         self.company_name_input = QLineEdit()
#         self.company_name_input.setPlaceholderText("Company Name")
#         self.company_name_input.setFixedHeight(35)
#         profile_layout.addWidget(self.company_name_input, 0, 1)
        
#         # Row 1: Industry
#         profile_layout.addWidget(QLabel("Industry:"), 1, 0)
#         self.industry_input = QLineEdit()
#         self.industry_input.setPlaceholderText("Industry")
#         self.industry_input.setFixedHeight(35)
#         profile_layout.addWidget(self.industry_input, 1, 1)
        
#         # Row 2: Location & Phone
#         profile_layout.addWidget(QLabel("Location:"), 2, 0)
#         self.location_input = QLineEdit()
#         self.location_input.setPlaceholderText("City, State")
#         self.location_input.setFixedHeight(35)
#         profile_layout.addWidget(self.location_input, 2, 1)
        
#         profile_layout.addWidget(QLabel("Phone:"), 2, 2)
#         self.phone_input = QLineEdit()
#         self.phone_input.setPlaceholderText("Contact Phone")
#         self.phone_input.setFixedHeight(35)
#         profile_layout.addWidget(self.phone_input, 2, 3)
        
#         # Row 3: Website & Company Size
#         profile_layout.addWidget(QLabel("Website:"), 3, 0)
#         self.website_input = QLineEdit()
#         self.website_input.setPlaceholderText("https://www.company.com")
#         self.website_input.setFixedHeight(35)
#         profile_layout.addWidget(self.website_input, 3, 1)
        
#         profile_layout.addWidget(QLabel("Company Size:"), 3, 2)
#         self.company_size_input = QComboBox()
#         self.company_size_input.addItems(["1-10", "11-50", "51-200", "201-500", "500+"])
#         self.company_size_input.setFixedHeight(35)
#         profile_layout.addWidget(self.company_size_input, 3, 3)
        
#         # Row 4: Founded Year & Logo
#         profile_layout.addWidget(QLabel("Founded Year:"), 4, 0)
#         self.founded_year_input = QLineEdit()
#         self.founded_year_input.setPlaceholderText("e.g., 2010")
#         self.founded_year_input.setFixedHeight(35)
#         profile_layout.addWidget(self.founded_year_input, 4, 1)
        
#         profile_layout.addWidget(QLabel("Logo URL:"), 4, 2)
#         self.logo_input = QLineEdit()
#         self.logo_input.setPlaceholderText("Logo Path/URL")
#         self.logo_input.setFixedHeight(35)
#         profile_layout.addWidget(self.logo_input, 4, 3)
        
#         # Row 5: Social Media
#         profile_layout.addWidget(QLabel("Twitter:"), 5, 0)
#         self.twitter_input = QLineEdit()
#         self.twitter_input.setPlaceholderText("Twitter URL")
#         self.twitter_input.setFixedHeight(35)
#         profile_layout.addWidget(self.twitter_input, 5, 1)
        
#         profile_layout.addWidget(QLabel("LinkedIn:"), 5, 2)
#         self.linkedin_input = QLineEdit()
#         self.linkedin_input.setPlaceholderText("LinkedIn URL")
#         self.linkedin_input.setFixedHeight(35)
#         profile_layout.addWidget(self.linkedin_input, 5, 3)
        
#         # Row 6: Description
#         profile_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.desc_input = QTextEdit()
#         self.desc_input.setPlaceholderText("Company Description")
#         self.desc_input.setMaximumHeight(60)
#         profile_layout.addWidget(self.desc_input, 6, 1, 1, 3)
        
#         # Row 7: Update Button
#         update_btn = QPushButton("UPDATE COMPANY PROFILE")
#         update_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 10px; border-radius: 8px; font-weight: bold;")
#         update_btn.clicked.connect(self.update_company_profile)
#         profile_layout.addWidget(update_btn, 7, 0, 1, 4)
        
#         main_layout.addWidget(profile_group)
        
#         # Post Job Section
#         post_group = QGroupBox("Post New Job")
#         post_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#         """)
#         post_layout = QGridLayout(post_group)
#         post_layout.setSpacing(10)
        
#         # Job Title
#         post_layout.addWidget(QLabel("Job Title:"), 0, 0)
#         self.job_title = QLineEdit()
#         self.job_title.setPlaceholderText("Job Title")
#         post_layout.addWidget(self.job_title, 0, 1, 1, 3)
        
#         # Location
#         post_layout.addWidget(QLabel("Location:"), 1, 0)
#         self.job_location = QLineEdit()
#         self.job_location.setPlaceholderText("Location")
#         post_layout.addWidget(self.job_location, 1, 1, 1, 3)
        
#         # Salary Range
#         post_layout.addWidget(QLabel("Min Salary:"), 2, 0)
#         self.salary_min = QLineEdit()
#         self.salary_min.setPlaceholderText("Min Salary")
#         post_layout.addWidget(self.salary_min, 2, 1)
        
#         post_layout.addWidget(QLabel("Max Salary:"), 2, 2)
#         self.salary_max = QLineEdit()
#         self.salary_max.setPlaceholderText("Max Salary")
#         post_layout.addWidget(self.salary_max, 2, 3)
        
#         # Job Type & Experience
#         post_layout.addWidget(QLabel("Job Type:"), 3, 0)
#         self.job_type = QComboBox()
#         self.job_type.addItems(["Full-time", "Part-time", "Contract", "Remote", "Internship"])
#         post_layout.addWidget(self.job_type, 3, 1)
        
#         post_layout.addWidget(QLabel("Experience Required:"), 3, 2)
#         self.exp_required = QLineEdit()
#         self.exp_required.setPlaceholderText("e.g., 2+ years")
#         post_layout.addWidget(self.exp_required, 3, 3)
        
#         # Category
#         post_layout.addWidget(QLabel("Category:"), 4, 0)
#         self.category = QLineEdit()
#         self.category.setPlaceholderText("e.g., Engineering, Marketing, Sales")
#         post_layout.addWidget(self.category, 4, 1, 1, 3)
        
#         # Featured Job
#         self.is_featured = QCheckBox("⭐ Featured Job (Paid Listing - More Visibility)")
#         post_layout.addWidget(self.is_featured, 5, 0, 1, 4)
        
#         # Description
#         post_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.job_desc = QTextEdit()
#         self.job_desc.setPlaceholderText("Job Description")
#         self.job_desc.setMaximumHeight(80)
#         post_layout.addWidget(self.job_desc, 6, 1, 1, 3)
        
#         # Requirements
#         post_layout.addWidget(QLabel("Requirements:"), 7, 0)
#         self.job_req = QTextEdit()
#         self.job_req.setPlaceholderText("Requirements")
#         self.job_req.setMaximumHeight(80)
#         post_layout.addWidget(self.job_req, 7, 1, 1, 3)
        
#         # Skills Required
#         post_layout.addWidget(QLabel("Skills Required:"), 8, 0)
#         self.skills_required = QLineEdit()
#         self.skills_required.setPlaceholderText("Python, SQL, React, etc.")
#         post_layout.addWidget(self.skills_required, 8, 1, 1, 3)
        
#         # Post Button
#         post_btn = QPushButton("POST JOB")
#         post_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 12px; border-radius: 8px; font-weight: bold; font-size: 14px;")
#         post_btn.clicked.connect(self.post_job)
#         post_layout.addWidget(post_btn, 9, 0, 1, 4)
        
#         main_layout.addWidget(post_group)
        
#         # Tabs for Jobs and Applications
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
        
#         # My Jobs Tab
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
        
#         edit_btn = QPushButton("✏️ Edit Selected Job")
#         edit_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 8px; border-radius: 8px;")
#         edit_btn.clicked.connect(self.edit_job)
#         jobs_btn_layout.addWidget(edit_btn)
        
#         close_btn = QPushButton("❌ Close Selected Job")
#         close_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px; border-radius: 8px;")
#         close_btn.clicked.connect(self.close_job)
#         jobs_btn_layout.addWidget(close_btn)
        
#         refresh_btn = QPushButton("🔄 Refresh")
#         refresh_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px; border-radius: 8px;")
#         refresh_btn.clicked.connect(self.load_my_jobs)
#         jobs_btn_layout.addWidget(refresh_btn)
        
#         jobs_layout.addLayout(jobs_btn_layout)
#         self.tabs.addTab(jobs_tab, "📋 My Jobs")
        
#         # Applications Tab
#         apps_tab = QWidget()
#         apps_layout = QVBoxLayout(apps_tab)
        
#         # Filter Section
#         filter_frame = QFrame()
#         filter_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         filter_layout = QHBoxLayout(filter_frame)
        
#         filter_layout.addWidget(QLabel("Filter by Skill:"))
#         self.skill_filter = QLineEdit()
#         self.skill_filter.setPlaceholderText("Enter skill...")
#         self.skill_filter.setStyleSheet("padding: 5px; border-radius: 5px; border: 1px solid #14213D;")
#         filter_layout.addWidget(self.skill_filter)
        
#         filter_btn = QPushButton("Apply Filter")
#         filter_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         filter_btn.clicked.connect(self.filter_applications)
#         filter_layout.addWidget(filter_btn)
        
#         clear_filter_btn = QPushButton("Clear")
#         clear_filter_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         clear_filter_btn.clicked.connect(self.load_applications)
#         filter_layout.addWidget(clear_filter_btn)
        
#         apps_layout.addWidget(filter_frame)
        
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
        
#         download_btn = QPushButton("📥 Download Resume")
#         download_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px; border-radius: 8px;")
#         download_btn.clicked.connect(self.download_resume)
#         apps_btn_layout.addWidget(download_btn)
        
#         interview_btn = QPushButton("📅 Schedule Interview")
#         interview_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 8px; border-radius: 8px;")
#         interview_btn.clicked.connect(self.schedule_interview)
#         apps_btn_layout.addWidget(interview_btn)
        
#         rate_btn = QPushButton("⭐ Rate Candidate")
#         rate_btn.setStyleSheet(f"background-color: {COLORS['warning']}; color: {COLORS['primary']}; padding: 8px; border-radius: 8px;")
#         rate_btn.clicked.connect(self.rate_candidate)
#         apps_btn_layout.addWidget(rate_btn)
        
#         status_combo = QComboBox()
#         status_combo.addItems(["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"])
#         status_combo.setCurrentIndex(0)
#         apps_btn_layout.addWidget(QLabel("Update Status:"))
#         apps_btn_layout.addWidget(status_combo)
        
#         update_status_btn = QPushButton("Update")
#         update_status_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 8px; border-radius: 8px;")
#         update_status_btn.clicked.connect(lambda: self.update_status(status_combo.currentText()))
#         apps_btn_layout.addWidget(update_status_btn)
        
#         apps_layout.addLayout(apps_btn_layout)
#         self.tabs.addTab(apps_tab, "📌 Applications")
        
#         # Interviews Tab
#         interviews_tab = QWidget()
#         interviews_layout = QVBoxLayout(interviews_tab)
        
#         view_interviews_btn = QPushButton("📅 View All Interviews")
#         view_interviews_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 15px; border-radius: 8px; font-size: 14px;")
#         view_interviews_btn.clicked.connect(self.view_interviews)
#         interviews_layout.addWidget(view_interviews_btn)
        
#         self.tabs.addTab(interviews_tab, "📅 Interviews")
        
#         main_layout.addWidget(self.tabs)
    
#     def create_stat_card(self, label, value):
#         card = QFrame()
#         card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#             }}
#         """)
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(20, 15, 20, 15)
        
#         value_label = QLabel(value)
#         value_label.setFont(QFont("Arial", 24, QFont.Bold))
#         value_label.setStyleSheet(f"color: {COLORS['accent']};")
#         value_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(value_label)
        
#         name_label = QLabel(label)
#         name_label.setStyleSheet(f"color: {COLORS['primary']};")
#         name_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(name_label)
        
#         return card
    
#     def load_company_profile(self):
#         company = self.db.get_employer_profile(self.user_id)
#         if company:
#             self.company_name_input.setText(company.get('company_name', ''))
#             self.industry_input.setText(company.get('industry', ''))
#             self.location_input.setText(company.get('location', ''))
#             self.phone_input.setText(company.get('contact_phone', ''))
#             self.website_input.setText(company.get('website_url', ''))
#             self.logo_input.setText(company.get('logo_path', ''))
#             self.desc_input.setText(company.get('company_description', ''))
#             self.twitter_input.setText(company.get('twitter_url', ''))
#             self.linkedin_input.setText(company.get('linkedin_url', ''))
            
#             size = company.get('company_size', '')
#             idx = self.company_size_input.findText(size)
#             if idx >= 0:
#                 self.company_size_input.setCurrentIndex(idx)
            
#             founded = company.get('founded_year', '')
#             if founded:
#                 self.founded_year_input.setText(str(founded))
    
#     def update_company_profile(self):
#         success = self.db.update_employer_profile(
#             self.employer_id,
#             self.company_name_input.text(),
#             self.industry_input.text(),
#             self.location_input.text(),
#             self.phone_input.text(),
#             self.website_input.text(),
#             self.company_size_input.currentText(),
#             self.founded_year_input.text() if self.founded_year_input.text() else None,
#             self.desc_input.toPlainText(),
#             self.logo_input.text(),
#             self.twitter_input.text(),
#             self.linkedin_input.text(),
#             ""
#         )
#         if success:
#             QMessageBox.information(self, "Success", "Company profile updated successfully!")
#             self.load_company_profile()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update profile")
    
#     def post_job(self):
#         title = self.job_title.text()
#         location = self.job_location.text()
#         desc = self.job_desc.toPlainText()
#         req = self.job_req.toPlainText()
        
#         if not title or not location or not desc or not req:
#             QMessageBox.warning(self, "Error", "Please fill all required fields (Title, Location, Description, Requirements)")
#             return
        
#         try:
#             salary_min = int(self.salary_min.text()) if self.salary_min.text() else None
#             salary_max = int(self.salary_max.text()) if self.salary_max.text() else None
#         except ValueError:
#             QMessageBox.warning(self, "Error", "Salary must be numbers")
#             return
        
#         job_id = self.db.post_job(
#             self.employer_id, title, desc, req, location,
#             salary_min, salary_max, self.job_type.currentText(),
#             1 if self.is_featured.isChecked() else 0,
#             self.exp_required.text(),
#             "",
#             self.category.text(),
#             self.skills_required.text()
#         )
        
#         if job_id:
#             QMessageBox.information(self, "Success", "Job posted successfully!")
#             self.job_title.clear()
#             self.job_location.clear()
#             self.salary_min.clear()
#             self.salary_max.clear()
#             self.job_desc.clear()
#             self.job_req.clear()
#             self.exp_required.clear()
#             self.category.clear()
#             self.skills_required.clear()
#             self.is_featured.setChecked(False)
#             self.load_my_jobs()
#             self.update_stats()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to post job")
    
#     def load_my_jobs(self):
#         self.jobs_list.clear()
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         for job in jobs:
#             featured = "⭐ " if job['is_featured'] else ""
#             status = "Active" if job['is_active'] else "Closed"
#             text = f"{featured}{job['title']} - {job['location']} | {status} | Apps: {job.get('total_applications', 0)} | Hired: {job.get('hired_count', 0)}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job)
#             self.jobs_list.addItem(item)
#         self.update_stats()
    
#     def load_applications(self):
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         for app in apps:
#             status_display = app.get('app_status', app.get('status', 'Applied'))
#             text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']} | 📧 {app.get('email', 'N/A')} | Status: {status_display} | Skills: {app.get('skills', 'N/A')[:50]}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, app)
#             self.apps_list.addItem(item)
#         self.update_stats()
    
#     def filter_applications(self):
#         skill = self.skill_filter.text().lower()
#         if not skill:
#             self.load_applications()
#             return
        
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         for app in apps:
#             if skill in app.get('skills', '').lower():
#                 text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']} | Status: {app.get('app_status', app.get('status', 'Applied'))}"
#                 item = QListWidgetItem(text)
#                 item.setData(Qt.UserRole, app)
#                 self.apps_list.addItem(item)
    
#     def update_stats(self):
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         total_jobs = len(jobs)
#         self.jobs_card.layout().itemAt(0).widget().setText(str(total_jobs))
        
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         total_apps = len(apps)
#         self.apps_card.layout().itemAt(0).widget().setText(str(total_apps))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         hired = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Hired')
#         self.hired_card.layout().itemAt(0).widget().setText(str(hired))
    
#     def edit_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Cannot edit a closed job")
#             return
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Edit Job")
#         dialog.resize(550, 500)
#         dialog.setStyleSheet(f"background-color: {COLORS['background']};")
#         layout = QVBoxLayout(dialog)
#         layout.setSpacing(10)
#         layout.setContentsMargins(20, 20, 20, 20)
        
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none;")
        
#         content = QWidget()
#         form_layout = QVBoxLayout(content)
#         form_layout.setSpacing(10)
        
#         # Title
#         form_layout.addWidget(QLabel("Job Title:"))
#         title_input = QLineEdit(job['title'])
#         title_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(title_input)
        
#         # Location
#         form_layout.addWidget(QLabel("Location:"))
#         location_input = QLineEdit(job['location'])
#         location_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(location_input)
        
#         # Description
#         form_layout.addWidget(QLabel("Description:"))
#         desc_input = QTextEdit(job['description'])
#         desc_input.setMaximumHeight(100)
#         desc_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(desc_input)
        
#         # Requirements
#         form_layout.addWidget(QLabel("Requirements:"))
#         req_input = QTextEdit(job['requirements'])
#         req_input.setMaximumHeight(100)
#         req_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(req_input)
        
#         scroll.setWidget(content)
#         layout.addWidget(scroll)
        
#         def save():
#             if not title_input.text() or not location_input.text():
#                 QMessageBox.warning(dialog, "Error", "Title and Location are required")
#                 return
#             self.db.update_job(job['job_id'], title_input.text(), desc_input.toPlainText(), 
#                               req_input.toPlainText(), location_input.text())
#             dialog.accept()
#             self.load_my_jobs()
#             QMessageBox.information(self, "Success", "Job updated successfully!")
        
#         save_btn = QPushButton("Save Changes")
#         save_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 10px; border-radius: 8px; font-weight: bold;")
#         save_btn.clicked.connect(save)
#         layout.addWidget(save_btn)
        
#         cancel_btn = QPushButton("Cancel")
#         cancel_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 10px; border-radius: 8px;")
#         cancel_btn.clicked.connect(dialog.reject)
#         layout.addWidget(cancel_btn)
        
#         dialog.exec_()
    
#     def close_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Job is already closed")
#             return
        
#         reply = QMessageBox.question(self, "Confirm Close", f"Are you sure you want to close '{job['title']}'?",
#                                      QMessageBox.Yes | QMessageBox.No)
#         if reply == QMessageBox.Yes:
#             if self.db.close_job(job['job_id']):
#                 QMessageBox.information(self, "Success", "Job closed successfully")
#                 self.load_my_jobs()
#             else:
#                 QMessageBox.warning(self, "Error", "Failed to close job")
    
#     def update_status(self, status):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         app_id = app.get('application_id')
#         if not app_id:
#             QMessageBox.warning(self, "Error", "Invalid application")
#             return
        
#         if self.db.update_application_status(app_id, status):
#             QMessageBox.information(self, "Success", f"Status updated to {status}")
#             self.load_applications()
#             # Create notification for seeker
#             self.db.create_notification(app.get('user_id', 0), "Application Status Updated", 
#                                        f"Your application for {app['title']} has been {status}", 'status_update')
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update status")
    
#     def download_resume(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         resume_info = self.db.download_resume(app['application_id'], self.employer_id)
        
#         if resume_info and resume_info.get('resume_path') and os.path.exists(resume_info['resume_path']):
#             save_path, _ = QFileDialog.getSaveFileName(self, "Save Resume", 
#                 f"{resume_info['first_name']}_{resume_info['last_name']}_resume.pdf",
#                 "PDF Files (*.pdf);;All Files (*)")
#             if save_path:
#                 shutil.copy(resume_info['resume_path'], save_path)
#                 QMessageBox.information(self, "Success", "Resume downloaded successfully!")
#         else:
#             QMessageBox.warning(self, "Error", "Resume not available for this applicant")
    
#     def schedule_interview(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Schedule Interview")
#         dialog.resize(500, 550)
#         dialog.setStyleSheet(f"background-color: {COLORS['background']};")
#         layout = QVBoxLayout(dialog)
#         layout.setSpacing(15)
#         layout.setContentsMargins(25, 25, 25, 25)
        
#         # Candidate Info
#         info_frame = QFrame()
#         info_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         info_layout = QVBoxLayout(info_frame)
#         info_layout.addWidget(QLabel(f"<b>Candidate:</b> {app['first_name']} {app['last_name']}"))
#         info_layout.addWidget(QLabel(f"<b>Job:</b> {app['title']}"))
#         info_layout.addWidget(QLabel(f"<b>Email:</b> {app.get('email', 'N/A')}"))
#         layout.addWidget(info_frame)
        
#         # Date
#         layout.addWidget(QLabel("Interview Date:"))
#         date_edit = QDateEdit()
#         date_edit.setCalendarPopup(True)
#         date_edit.setDate(QDate.currentDate().addDays(3))
#         date_edit.setMinimumDate(QDate.currentDate())
#         date_edit.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(date_edit)
        
#         # Time
#         layout.addWidget(QLabel("Interview Time:"))
#         time_edit = QTimeEdit()
#         time_edit.setTime(QTime(10, 0))
#         time_edit.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(time_edit)
        
#         # Duration
#         layout.addWidget(QLabel("Duration (minutes):"))
#         duration_combo = QComboBox()
#         duration_combo.addItems(["30", "45", "60", "90", "120"])
#         duration_combo.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(duration_combo)
        
#         # Interview Type
#         layout.addWidget(QLabel("Interview Type:"))
#         type_combo = QComboBox()
#         type_combo.addItems(["Online", "In-person", "Phone"])
#         type_combo.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(type_combo)
        
#         # Meeting Link
#         layout.addWidget(QLabel("Meeting Link (for online):"))
#         link_input = QLineEdit()
#         link_input.setPlaceholderText("https://meet.google.com/... or Zoom link")
#         link_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(link_input)
        
#         # Location
#         layout.addWidget(QLabel("Location (for in-person):"))
#         location_input = QLineEdit()
#         location_input.setPlaceholderText("Office address")
#         location_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(location_input)
        
#         # Interviewer
#         layout.addWidget(QLabel("Interviewer Name:"))
#         interviewer_input = QLineEdit()
#         interviewer_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(interviewer_input)
        
#         # Notes
#         layout.addWidget(QLabel("Additional Notes:"))
#         notes_input = QTextEdit()
#         notes_input.setMaximumHeight(80)
#         notes_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(notes_input)
        
#         # Buttons
#         btn_layout = QHBoxLayout()
        
#         def schedule():
#             interview_id = self.db.schedule_interview(
#                 app['application_id'],
#                 date_edit.date().toString("yyyy-MM-dd"),
#                 time_edit.time().toString("HH:mm:ss"),
#                 int(duration_combo.currentText()),
#                 type_combo.currentText(), link_input.text(),
#                 location_input.text(), interviewer_input.text(),
#                 notes_input.toPlainText()
#             )
#             if interview_id:
#                 QMessageBox.information(dialog, "Success", "Interview scheduled successfully!\nNotification sent to candidate.")
#                 dialog.accept()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to schedule interview")
        
#         schedule_btn = QPushButton("Schedule Interview")
#         schedule_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 12px; border-radius: 8px; font-weight: bold;")
#         schedule_btn.clicked.connect(schedule)
#         btn_layout.addWidget(schedule_btn)
        
#         cancel_btn = QPushButton("Cancel")
#         cancel_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 12px; border-radius: 8px;")
#         cancel_btn.clicked.connect(dialog.reject)
#         btn_layout.addWidget(cancel_btn)
        
#         layout.addLayout(btn_layout)
        
#         dialog.exec_()
    
#     def rate_candidate(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Rate Candidate")
#         dialog.setFixedSize(450, 400)
#         dialog.setStyleSheet(f"background-color: {COLORS['background']};")
#         layout = QVBoxLayout(dialog)
#         layout.setSpacing(15)
#         layout.setContentsMargins(25, 25, 25, 25)
        
#         layout.addWidget(QLabel(f"Rate {app['first_name']} {app['last_name']}"))
#         layout.addWidget(QLabel(f"Position: {app['title']}"))
        
#         # Stars
#         rating_label = QLabel("Rating:")
#         rating_label.setStyleSheet("font-weight: bold;")
#         layout.addWidget(rating_label)
        
#         rating_group = QButtonGroup()
#         rating_layout = QHBoxLayout()
#         star_buttons = []
        
#         for i in range(1, 6):
#             btn = QPushButton("☆")
#             btn.setFixedSize(50, 50)
#             btn.setFont(QFont("Arial", 20))
#             btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['background']};
#                     border: 2px solid {COLORS['secondary']};
#                     border-radius: 25px;
#                 }}
#                 QPushButton:checked {{
#                     background-color: {COLORS['accent']};
#                     color: {COLORS['primary']};
#                 }}
#             """)
#             btn.setCheckable(True)
#             rating_group.addButton(btn, i)
#             rating_layout.addWidget(btn)
#             star_buttons.append(btn)
        
#         rating_layout.addStretch()
#         layout.addLayout(rating_layout)
        
#         # Feedback
#         layout.addWidget(QLabel("Feedback:"))
#         feedback_input = QTextEdit()
#         feedback_input.setPlaceholderText("Share your feedback about this candidate...")
#         feedback_input.setMaximumHeight(100)
#         feedback_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(feedback_input)
        
#         def submit():
#             selected_btn = rating_group.checkedButton()
#             if not selected_btn:
#                 QMessageBox.warning(dialog, "Error", "Please select a rating")
#                 return
            
#             rating_value = rating_group.id(selected_btn)
#             feedback = feedback_input.toPlainText()
            
#             # Get seeker user_id
#             cursor = self.db.conn.cursor()
#             cursor.execute("SELECT user_id FROM job_seekers WHERE seeker_id = %s", (app['seeker_id'],))
#             result = cursor.fetchone()
#             cursor.close()
            
#             if result:
#                 self.db.add_rating(self.user_id, result['user_id'], rating_value, feedback, 'employer_to_seeker', app['application_id'])
#                 QMessageBox.information(dialog, "Success", "Rating submitted successfully!")
#                 dialog.accept()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to submit rating")
        
#         submit_btn = QPushButton("Submit Rating")
#         submit_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 12px; border-radius: 8px; font-weight: bold;")
#         submit_btn.clicked.connect(submit)
#         layout.addWidget(submit_btn)
        
#         dialog.exec_()
    
#     def open_company_profile(self):
#         from profile_window import EmployerProfileWindow
#         self.profile_win = EmployerProfileWindow(self.db, self.user_id)
#         self.profile_win.show()
    
#     def open_analytics(self):
#         from analytics_window import AnalyticsWindow
#         self.analytics_win = AnalyticsWindow(self.db, self.employer_id)
#         self.analytics_win.show()
    
#     def open_messages(self):
#         from messages_window import MessagesWindow
#         self.messages_win = MessagesWindow(self.db, self.user_id)
#         self.messages_win.show()
    
#     def view_interviews(self):
#         interview_win = InterviewWindow(self.db, self.user_id, 'employer')
#         interview_win.show()
    
#     def load_notifications(self):
#         notifications = self.db.get_notifications(self.user_id, unread_only=True)
#         if notifications:
#             for notif in notifications[:3]:  # Show first 3 notifications
#                 QMessageBox.information(self, notif['title'], notif['message'])
#                 self.db.mark_notification_read(notif['notification_id'])
    
#     def logout(self):
#         self.close()
#         from login_window import LoginWindow
#         self.login = LoginWindow()
#         self.login.show()



# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from interview_window import InterviewWindow
# from messages_window import MessagesWindow
# from analytics_window import AnalyticsWindow
# from ratings_window import RatingsWindow
# from profile_window import EmployerProfileWindow
# import shutil
# import os

# class EmployerDashboard(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.employer_id = self.db.get_employer_id(user_id)
        
#         self.setWindowTitle("Employer Dashboard")
#         self.setMinimumSize(1000, 700)
#         self.resize(1200, 850)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_company_profile()
#         self.load_my_jobs()
#         self.load_applications()
#         self.load_notifications()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 1200) // 2
#         y = (screen.height() - 850) // 2
#         self.setGeometry(x, y, 1200, 850)
    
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
        
#         title = QLabel("🏢 EMPLOYER DASHBOARD")
#         title.setFont(QFont("Arial", 20, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         # Header Buttons
#         profile_btn = QPushButton("👤 COMPANY PROFILE")
#         profile_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         profile_btn.clicked.connect(self.open_company_profile)
#         header_layout.addWidget(profile_btn)
        
#         analytics_btn = QPushButton("📊 ANALYTICS")
#         analytics_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         analytics_btn.clicked.connect(self.open_analytics)
#         header_layout.addWidget(analytics_btn)
        
#         messages_btn = QPushButton("💬 MESSAGES")
#         messages_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         messages_btn.clicked.connect(self.open_messages)
#         header_layout.addWidget(messages_btn)
        
#         logout_btn = QPushButton("LOGOUT")
#         logout_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px 15px; border-radius: 8px;")
#         logout_btn.clicked.connect(self.logout)
#         header_layout.addWidget(logout_btn)
        
#         content_layout.addWidget(header)
        
#         # Stats Cards Row
#         stats_frame = QFrame()
#         stats_layout = QHBoxLayout(stats_frame)
#         stats_layout.setSpacing(15)
        
#         self.jobs_card = self.create_stat_card("Total Jobs", "0")
#         stats_layout.addWidget(self.jobs_card)
        
#         self.apps_card = self.create_stat_card("Applications", "0")
#         stats_layout.addWidget(self.apps_card)
        
#         self.shortlisted_card = self.create_stat_card("Shortlisted", "0")
#         stats_layout.addWidget(self.shortlisted_card)
        
#         self.hired_card = self.create_stat_card("Total Hired", "0")
#         stats_layout.addWidget(self.hired_card)
        
#         content_layout.addWidget(stats_frame)
        
#         # Company Profile Section
#         profile_group = QGroupBox("Company Profile")
#         profile_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#             QGroupBox::title {{
#                 subcontrol-origin: margin;
#                 left: 20px;
#                 padding: 0 5px 0 5px;
#             }}
#         """)
#         profile_layout = QGridLayout(profile_group)
#         profile_layout.setSpacing(10)
#         profile_layout.setContentsMargins(15, 20, 15, 15)
        
#         # Row 0: Company Name
#         profile_layout.addWidget(QLabel("Company Name:"), 0, 0)
#         self.company_name_input = QLineEdit()
#         self.company_name_input.setPlaceholderText("Company Name")
#         self.company_name_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.company_name_input, 0, 1, 1, 3)
        
#         # Row 1: Industry
#         profile_layout.addWidget(QLabel("Industry:"), 1, 0)
#         self.industry_input = QLineEdit()
#         self.industry_input.setPlaceholderText("Industry")
#         self.industry_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.industry_input, 1, 1, 1, 3)
        
#         # Row 2: Location & Phone
#         profile_layout.addWidget(QLabel("Location:"), 2, 0)
#         self.location_input = QLineEdit()
#         self.location_input.setPlaceholderText("City, State")
#         self.location_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.location_input, 2, 1)
        
#         profile_layout.addWidget(QLabel("Phone:"), 2, 2)
#         self.phone_input = QLineEdit()
#         self.phone_input.setPlaceholderText("Contact Phone")
#         self.phone_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.phone_input, 2, 3)
        
#         # Row 3: Website & Company Size
#         profile_layout.addWidget(QLabel("Website:"), 3, 0)
#         self.website_input = QLineEdit()
#         self.website_input.setPlaceholderText("https://www.company.com")
#         self.website_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.website_input, 3, 1)
        
#         profile_layout.addWidget(QLabel("Company Size:"), 3, 2)
#         self.company_size_input = QComboBox()
#         self.company_size_input.addItems(["1-10", "11-50", "51-200", "201-500", "500+"])
#         self.company_size_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.company_size_input, 3, 3)
        
#         # Row 4: Founded Year & Logo
#         profile_layout.addWidget(QLabel("Founded Year:"), 4, 0)
#         self.founded_year_input = QLineEdit()
#         self.founded_year_input.setPlaceholderText("e.g., 2010")
#         self.founded_year_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.founded_year_input, 4, 1)
        
#         profile_layout.addWidget(QLabel("Logo URL:"), 4, 2)
#         self.logo_input = QLineEdit()
#         self.logo_input.setPlaceholderText("Logo Path/URL")
#         self.logo_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.logo_input, 4, 3)
        
#         # Row 5: Social Media
#         profile_layout.addWidget(QLabel("Twitter:"), 5, 0)
#         self.twitter_input = QLineEdit()
#         self.twitter_input.setPlaceholderText("Twitter URL")
#         self.twitter_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.twitter_input, 5, 1)
        
#         profile_layout.addWidget(QLabel("LinkedIn:"), 5, 2)
#         self.linkedin_input = QLineEdit()
#         self.linkedin_input.setPlaceholderText("LinkedIn URL")
#         self.linkedin_input.setMinimumHeight(35)
#         profile_layout.addWidget(self.linkedin_input, 5, 3)
        
#         # Row 6: Description
#         profile_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.desc_input = QTextEdit()
#         self.desc_input.setPlaceholderText("Company Description")
#         self.desc_input.setMinimumHeight(60)
#         self.desc_input.setMaximumHeight(80)
#         profile_layout.addWidget(self.desc_input, 6, 1, 1, 3)
        
#         # Row 7: Update Button
#         update_btn = QPushButton("UPDATE COMPANY PROFILE")
#         update_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 10px; border-radius: 8px; font-weight: bold;")
#         update_btn.clicked.connect(self.update_company_profile)
#         profile_layout.addWidget(update_btn, 7, 0, 1, 4)
        
#         content_layout.addWidget(profile_group)
        
#         # Post Job Section
#         post_group = QGroupBox("Post New Job")
#         post_group.setStyleSheet(f"""
#             QGroupBox {{
#                 font-weight: bold;
#                 font-size: 14px;
#                 border: 2px solid {COLORS['secondary']};
#                 border-radius: 10px;
#                 margin-top: 10px;
#                 padding-top: 10px;
#             }}
#         """)
#         post_layout = QGridLayout(post_group)
#         post_layout.setSpacing(10)
#         post_layout.setContentsMargins(15, 20, 15, 15)
        
#         # Job Title
#         post_layout.addWidget(QLabel("Job Title:"), 0, 0)
#         self.job_title = QLineEdit()
#         self.job_title.setPlaceholderText("Job Title")
#         post_layout.addWidget(self.job_title, 0, 1, 1, 3)
        
#         # Location
#         post_layout.addWidget(QLabel("Location:"), 1, 0)
#         self.job_location = QLineEdit()
#         self.job_location.setPlaceholderText("Location")
#         post_layout.addWidget(self.job_location, 1, 1, 1, 3)
        
#         # Salary Range
#         post_layout.addWidget(QLabel("Min Salary:"), 2, 0)
#         self.salary_min = QLineEdit()
#         self.salary_min.setPlaceholderText("Min Salary")
#         post_layout.addWidget(self.salary_min, 2, 1)
        
#         post_layout.addWidget(QLabel("Max Salary:"), 2, 2)
#         self.salary_max = QLineEdit()
#         self.salary_max.setPlaceholderText("Max Salary")
#         post_layout.addWidget(self.salary_max, 2, 3)
        
#         # Job Type & Experience
#         post_layout.addWidget(QLabel("Job Type:"), 3, 0)
#         self.job_type = QComboBox()
#         self.job_type.addItems(["Full-time", "Part-time", "Contract", "Remote", "Internship"])
#         post_layout.addWidget(self.job_type, 3, 1)
        
#         post_layout.addWidget(QLabel("Experience Required:"), 3, 2)
#         self.exp_required = QLineEdit()
#         self.exp_required.setPlaceholderText("e.g., 2+ years")
#         post_layout.addWidget(self.exp_required, 3, 3)
        
#         # Category
#         post_layout.addWidget(QLabel("Category:"), 4, 0)
#         self.category = QLineEdit()
#         self.category.setPlaceholderText("e.g., Engineering, Marketing, Sales")
#         post_layout.addWidget(self.category, 4, 1, 1, 3)
        
#         # Featured Job
#         self.is_featured = QCheckBox("⭐ Featured Job (Paid Listing - More Visibility)")
#         post_layout.addWidget(self.is_featured, 5, 0, 1, 4)
        
#         # Description
#         post_layout.addWidget(QLabel("Description:"), 6, 0)
#         self.job_desc = QTextEdit()
#         self.job_desc.setPlaceholderText("Job Description")
#         self.job_desc.setMinimumHeight(70)
#         self.job_desc.setMaximumHeight(80)
#         post_layout.addWidget(self.job_desc, 6, 1, 1, 3)
        
#         # Requirements
#         post_layout.addWidget(QLabel("Requirements:"), 7, 0)
#         self.job_req = QTextEdit()
#         self.job_req.setPlaceholderText("Requirements")
#         self.job_req.setMinimumHeight(70)
#         self.job_req.setMaximumHeight(80)
#         post_layout.addWidget(self.job_req, 7, 1, 1, 3)
        
#         # Skills Required
#         post_layout.addWidget(QLabel("Skills Required:"), 8, 0)
#         self.skills_required = QLineEdit()
#         self.skills_required.setPlaceholderText("Python, SQL, React, etc.")
#         post_layout.addWidget(self.skills_required, 8, 1, 1, 3)
        
#         # Post Button
#         post_btn = QPushButton("POST JOB")
#         post_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 12px; border-radius: 8px; font-weight: bold; font-size: 14px;")
#         post_btn.clicked.connect(self.post_job)
#         post_layout.addWidget(post_btn, 9, 0, 1, 4)
        
#         content_layout.addWidget(post_group)
        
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
        
#         # My Jobs Tab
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
        
#         edit_btn = QPushButton("✏️ Edit Selected Job")
#         edit_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 8px; border-radius: 8px;")
#         edit_btn.clicked.connect(self.edit_job)
#         jobs_btn_layout.addWidget(edit_btn)
        
#         close_btn = QPushButton("❌ Close Selected Job")
#         close_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px; border-radius: 8px;")
#         close_btn.clicked.connect(self.close_job)
#         jobs_btn_layout.addWidget(close_btn)
        
#         refresh_btn = QPushButton("🔄 Refresh")
#         refresh_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px; border-radius: 8px;")
#         refresh_btn.clicked.connect(self.load_my_jobs)
#         jobs_btn_layout.addWidget(refresh_btn)
        
#         jobs_layout.addLayout(jobs_btn_layout)
#         self.tabs.addTab(jobs_tab, "📋 My Jobs")
        
#         # Applications Tab
#         apps_tab = QWidget()
#         apps_layout = QVBoxLayout(apps_tab)
        
#         filter_frame = QFrame()
#         filter_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         filter_layout = QHBoxLayout(filter_frame)
        
#         filter_layout.addWidget(QLabel("Filter by Skill/Name:"))
#         self.skill_filter = QLineEdit()
#         self.skill_filter.setPlaceholderText("Enter skill, name, job title, experience, or certification...")
#         self.skill_filter.setStyleSheet("padding: 5px; border-radius: 5px; border: 1px solid #14213D;")
#         filter_layout.addWidget(self.skill_filter)
        
#         filter_btn = QPushButton("Apply Filter")
#         filter_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         filter_btn.clicked.connect(self.filter_applications)
#         filter_layout.addWidget(filter_btn)
        
#         clear_filter_btn = QPushButton("Clear")
#         clear_filter_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 5px 15px; border-radius: 5px;")
#         clear_filter_btn.clicked.connect(self.clear_filter)
#         filter_layout.addWidget(clear_filter_btn)
        
#         apps_layout.addWidget(filter_frame)
        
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
#         apps_btn_layout.setSpacing(8)
        
#         download_btn = QPushButton("📥 Download Resume")
#         download_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 6px 12px; border-radius: 8px;")
#         download_btn.clicked.connect(self.download_resume)
#         apps_btn_layout.addWidget(download_btn)
        
#         interview_btn = QPushButton("📅 Schedule Interview")
#         interview_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 6px 12px; border-radius: 8px;")
#         interview_btn.clicked.connect(self.schedule_interview)
#         apps_btn_layout.addWidget(interview_btn)
        
#         rate_btn = QPushButton("⭐ Rate Candidate")
#         rate_btn.setStyleSheet(f"background-color: {COLORS['warning']}; color: {COLORS['primary']}; padding: 6px 12px; border-radius: 8px;")
#         rate_btn.clicked.connect(self.rate_candidate)
#         apps_btn_layout.addWidget(rate_btn)
        
#         self.status_combo = QComboBox()
#         self.status_combo.addItems(["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"])
#         self.status_combo.setCurrentIndex(0)
#         apps_btn_layout.addWidget(QLabel("Update Status:"))
#         apps_btn_layout.addWidget(self.status_combo)
        
#         update_status_btn = QPushButton("Update")
#         update_status_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 6px 15px; border-radius: 8px;")
#         update_status_btn.clicked.connect(self.update_status)
#         apps_btn_layout.addWidget(update_status_btn)
        
#         apps_layout.addLayout(apps_btn_layout)
#         self.tabs.addTab(apps_tab, "📌 Applications")
        
#         # Interviews Tab
#         interviews_tab = QWidget()
#         interviews_layout = QVBoxLayout(interviews_tab)
        
#         view_interviews_btn = QPushButton("📅 View All Interviews")
#         view_interviews_btn.setStyleSheet(f"background-color: {COLORS['primary']}; color: white; padding: 15px; border-radius: 8px; font-size: 14px;")
#         view_interviews_btn.clicked.connect(self.view_interviews)
#         interviews_layout.addWidget(view_interviews_btn)
        
#         self.tabs.addTab(interviews_tab, "📅 Interviews")
        
#         content_layout.addWidget(self.tabs)
#         content_layout.addStretch()
        
#         scroll.setWidget(content_widget)
#         main_layout.addWidget(scroll)
    
#     def create_stat_card(self, label, value):
#         card = QFrame()
#         card.setMinimumWidth(130)
#         card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: white;
#                 border-radius: 12px;
#             }}
#         """)
#         layout = QVBoxLayout(card)
#         layout.setContentsMargins(15, 12, 15, 12)
        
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
    
#     def load_company_profile(self):
#         company = self.db.get_employer_profile(self.user_id)
#         if company:
#             self.company_name_input.setText(company.get('company_name', ''))
#             self.industry_input.setText(company.get('industry', ''))
#             self.location_input.setText(company.get('location', ''))
#             self.phone_input.setText(company.get('contact_phone', ''))
#             self.website_input.setText(company.get('website_url', ''))
#             self.logo_input.setText(company.get('logo_path', ''))
#             self.desc_input.setText(company.get('company_description', ''))
#             self.twitter_input.setText(company.get('twitter_url', ''))
#             self.linkedin_input.setText(company.get('linkedin_url', ''))
            
#             size = company.get('company_size', '')
#             idx = self.company_size_input.findText(size)
#             if idx >= 0:
#                 self.company_size_input.setCurrentIndex(idx)
            
#             founded = company.get('founded_year', '')
#             if founded:
#                 self.founded_year_input.setText(str(founded))
    
#     def update_company_profile(self):
#         success = self.db.update_employer_profile(
#             self.employer_id,
#             self.company_name_input.text(),
#             self.industry_input.text(),
#             self.location_input.text(),
#             self.phone_input.text(),
#             self.website_input.text(),
#             self.company_size_input.currentText(),
#             self.founded_year_input.text() if self.founded_year_input.text() else None,
#             self.desc_input.toPlainText(),
#             self.logo_input.text(),
#             self.twitter_input.text(),
#             self.linkedin_input.text(),
#             ""
#         )
#         if success:
#             QMessageBox.information(self, "Success", "Company profile updated successfully!")
#             self.load_company_profile()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update profile")
    
#     def post_job(self):
#         title = self.job_title.text()
#         location = self.job_location.text()
#         desc = self.job_desc.toPlainText()
#         req = self.job_req.toPlainText()
    
#         if not title or not location or not desc or not req:
#             QMessageBox.warning(self, "Error", "Please fill all required fields")
#             return
    
#         try:
#             salary_min = int(self.salary_min.text()) if self.salary_min.text() else None
#             salary_max = int(self.salary_max.text()) if self.salary_max.text() else None
#         except ValueError:
#             QMessageBox.warning(self, "Error", "Salary must be numbers")
#             return
    
#         experience = self.exp_required.text() if hasattr(self, 'exp_required') else ""
#         category_text = self.category.text() if hasattr(self, 'category') else ""
#         skills = self.skills_required.text() if hasattr(self, 'skills_required') else ""
    
#         job_id = self.db.post_job(
#             self.employer_id, title, desc, req, location,
#             salary_min, salary_max, self.job_type.currentText(),
#             1 if self.is_featured.isChecked() else 0,
#             experience, "", category_text, skills
#         )
    
#         if job_id:
#             QMessageBox.information(self, "Success", "Job posted successfully!")
#             self.job_title.clear()
#             self.job_location.clear()
#             self.salary_min.clear()
#             self.salary_max.clear()
#             self.job_desc.clear()
#             self.job_req.clear()
#             if hasattr(self, 'exp_required'):
#                 self.exp_required.clear()
#             if hasattr(self, 'category'):
#                 self.category.clear()
#             if hasattr(self, 'skills_required'):
#                 self.skills_required.clear()
#             self.is_featured.setChecked(False)
#             self.load_my_jobs()
#             self.update_stats()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to post job")
    
#     def load_my_jobs(self):
#         self.jobs_list.clear()
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         for job in jobs:
#             featured = "⭐ " if job['is_featured'] else ""
#             status = "Active" if job['is_active'] else "Closed"
#             text = f"{featured}{job['title']} - {job['location']} | {status} | Apps: {job.get('total_applications', 0)}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job)
#             self.jobs_list.addItem(item)
#         self.update_stats()
    
#     def load_applications(self):
#         """Load all applications"""
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
        
#         if not apps:
#             self.apps_list.addItem("No applications received yet.")
#             self.apps_card.layout().itemAt(0).widget().setText("0")
#             self.shortlisted_card.layout().itemAt(0).widget().setText("0")
#             self.hired_card.layout().itemAt(0).widget().setText("0")
#             return
        
#         # Update stats
#         self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         hired = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Hired')
#         self.hired_card.layout().itemAt(0).widget().setText(str(hired))
        
#         for app in apps:
#             status = app.get('app_status', app.get('status', 'Applied'))
#             app_skills = app.get('skills', '')
#             if app_skills is None:
#                 app_skills = 'No skills listed'
            
#             if len(str(app_skills)) > 50:
#                 app_skills = str(app_skills)[:50] + "..."
            
#             text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']} | Status: {status} | Skills: {app_skills}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, app)
#             self.apps_list.addItem(item)
    
#     def filter_applications(self):
#         """Filter applications by skill, name, job title, experience, or certifications"""
#         search_term = self.skill_filter.text().strip().lower()
        
#         if not search_term:
#             self.load_applications()
#             return
        
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
        
#         if not apps:
#             self.apps_list.addItem("No applications to filter.")
#             return
        
#         filtered_count = 0
#         for app in apps:
#             # Get basic fields
#             app_skills = app.get('skills', '')
#             if app_skills is None:
#                 app_skills = ''
#             app_skills_lower = app_skills.lower()
            
#             first_name = app.get('first_name', '').lower()
#             last_name = app.get('last_name', '').lower()
#             job_title = app.get('title', '').lower()
#             email = app.get('email', '').lower()
            
#             # Get experience and certifications from seeker profile
#             seeker_id = app.get('seeker_id')
#             experience_years = 0
#             certifications = ''
            
#             if seeker_id:
#                 cursor = self.db.conn.cursor()
#                 cursor.execute("SELECT experience_years, certifications FROM job_seekers WHERE seeker_id = %s", (seeker_id,))
#                 seeker_data = cursor.fetchone()
#                 cursor.close()
#                 if seeker_data:
#                     experience_years = seeker_data.get('experience_years', 0)
#                     certifications = seeker_data.get('certifications', '')
            
#             experience_str = str(experience_years) + " years"
#             certifications_lower = certifications.lower() if certifications else ''
            
#             # Check if search term matches ANY field
#             if (search_term in app_skills_lower or 
#                 search_term in first_name or 
#                 search_term in last_name or 
#                 search_term in job_title or
#                 search_term in email or
#                 search_term in experience_str or
#                 search_term in certifications_lower):
                
#                 status = app.get('app_status', app.get('status', 'Applied'))
#                 display_skills = app_skills if app_skills else 'No skills listed'
#                 if len(display_skills) > 50:
#                     display_skills = display_skills[:50] + "..."
                
#                 # Show experience and certifications in the list item
#                 exp_display = f" | Exp: {experience_years} yrs" if experience_years > 0 else ""
#                 cert_display = f" | Cert: {certifications[:30]}..." if certifications and len(certifications) > 30 else (f" | Cert: {certifications}" if certifications else "")
                
#                 text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']}{exp_display}{cert_display}\n📊 Status: {status} | Skills: {display_skills}"
#                 item = QListWidgetItem(text)
#                 item.setData(Qt.UserRole, app)
#                 self.apps_list.addItem(item)
#                 filtered_count += 1
        
#         if filtered_count == 0:
#             self.apps_list.addItem(f"No applications found matching '{search_term}'")
    
#     def clear_filter(self):
#         """Clear the filter and show all applications"""
#         self.skill_filter.clear()
#         self.load_applications()
#         QMessageBox.information(self, "Filter Cleared", "Showing all applications.")
    
#     def update_stats(self):
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         total_jobs = len(jobs)
#         self.jobs_card.layout().itemAt(0).widget().setText(str(total_jobs))
        
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         total_apps = len(apps)
#         self.apps_card.layout().itemAt(0).widget().setText(str(total_apps))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         hired = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Hired')
#         self.hired_card.layout().itemAt(0).widget().setText(str(hired))
    
#     def edit_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Cannot edit a closed job")
#             return
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Edit Job")
#         dialog.resize(500, 400)
#         layout = QVBoxLayout(dialog)
        
#         title_input = QLineEdit(job['title'])
#         location_input = QLineEdit(job['location'])
#         desc_input = QTextEdit(job['description'])
#         req_input = QTextEdit(job['requirements'])
        
#         layout.addWidget(QLabel("Title:"))
#         layout.addWidget(title_input)
#         layout.addWidget(QLabel("Location:"))
#         layout.addWidget(location_input)
#         layout.addWidget(QLabel("Description:"))
#         layout.addWidget(desc_input)
#         layout.addWidget(QLabel("Requirements:"))
#         layout.addWidget(req_input)
        
#         def save():
#             self.db.update_job(job['job_id'], title_input.text(), desc_input.toPlainText(), 
#                               req_input.toPlainText(), location_input.text())
#             dialog.accept()
#             self.load_my_jobs()
        
#         save_btn = QPushButton("Save")
#         save_btn.clicked.connect(save)
#         layout.addWidget(save_btn)
        
#         dialog.exec_()
    
#     def close_job(self):
#         selected = self.jobs_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select a job first")
#             return
        
#         job = self.jobs_list.currentItem().data(Qt.UserRole)
#         if not job['is_active']:
#             QMessageBox.warning(self, "Error", "Job already closed")
#             return
        
#         reply = QMessageBox.question(self, "Confirm", "Close this job?", QMessageBox.Yes | QMessageBox.No)
#         if reply == QMessageBox.Yes:
#             if self.db.close_job(job['job_id']):
#                 QMessageBox.information(self, "Success", "Job closed")
#                 self.load_my_jobs()
#             else:
#                 QMessageBox.warning(self, "Error", "Failed to close job")
    
#     def update_status(self):
#         """Update application status"""
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         new_status = self.status_combo.currentText()
        
#         if self.db.update_application_status(app['application_id'], new_status):
#             QMessageBox.information(self, "Success", f"Status updated to {new_status}")
#             self.load_applications()
#             # Clear filter after update
#             self.skill_filter.clear()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update status")
    
#     def download_resume(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         resume_info = self.db.download_resume(app['application_id'], self.employer_id)
        
#         if resume_info and resume_info.get('resume_path') and os.path.exists(resume_info['resume_path']):
#             save_path, _ = QFileDialog.getSaveFileName(self, "Save Resume", 
#                 f"{resume_info['first_name']}_{resume_info['last_name']}_resume.pdf")
#             if save_path:
#                 shutil.copy(resume_info['resume_path'], save_path)
#                 QMessageBox.information(self, "Success", "Resume downloaded!")
#         else:
#             QMessageBox.warning(self, "Error", "Resume not available")
    
#     def schedule_interview(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Schedule Interview")
#         dialog.resize(450, 500)
#         layout = QVBoxLayout(dialog)
        
#         layout.addWidget(QLabel(f"Candidate: {app['first_name']} {app['last_name']}"))
#         layout.addWidget(QLabel(f"Job: {app['title']}"))
        
#         date_edit = QDateEdit()
#         date_edit.setCalendarPopup(True)
#         date_edit.setDate(QDate.currentDate().addDays(3))
#         layout.addWidget(QLabel("Date:"))
#         layout.addWidget(date_edit)
        
#         time_edit = QTimeEdit()
#         time_edit.setTime(QTime(10, 0))
#         layout.addWidget(QLabel("Time:"))
#         layout.addWidget(time_edit)
        
#         type_combo = QComboBox()
#         type_combo.addItems(["Online", "In-person", "Phone"])
#         layout.addWidget(QLabel("Interview Type:"))
#         layout.addWidget(type_combo)
        
#         link_input = QLineEdit()
#         link_input.setPlaceholderText("Meeting link (for online)")
#         layout.addWidget(link_input)
        
#         location_input = QLineEdit()
#         location_input.setPlaceholderText("Address (for in-person)")
#         layout.addWidget(location_input)
        
#         interviewer_input = QLineEdit()
#         layout.addWidget(interviewer_input)
        
#         def schedule():
#             interview_id = self.db.schedule_interview(
#                 app['application_id'],
#                 date_edit.date().toString("yyyy-MM-dd"),
#                 time_edit.time().toString("HH:mm:ss"),
#                 60, type_combo.currentText(), link_input.text(),
#                 location_input.text(), interviewer_input.text()
#             )
#             if interview_id:
#                 QMessageBox.information(dialog, "Success", "Interview scheduled!")
#                 dialog.accept()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to schedule")
        
#         schedule_btn = QPushButton("Schedule Interview")
#         schedule_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 10px; border-radius: 8px;")
#         schedule_btn.clicked.connect(schedule)
#         layout.addWidget(schedule_btn)
        
#         dialog.exec_()
    
#     def rate_candidate(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Please select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Rate Candidate")
#         dialog.setFixedSize(400, 350)
#         layout = QVBoxLayout(dialog)
        
#         layout.addWidget(QLabel(f"Rate {app['first_name']} {app['last_name']}"))
        
#         rating_group = QButtonGroup()
#         rating_layout = QHBoxLayout()
        
#         for i in range(1, 6):
#             btn = QPushButton("☆")
#             btn.setFixedSize(40, 40)
#             btn.setCheckable(True)
#             rating_group.addButton(btn, i)
#             rating_layout.addWidget(btn)
        
#         layout.addLayout(rating_layout)
        
#         feedback_input = QTextEdit()
#         feedback_input.setPlaceholderText("Feedback...")
#         layout.addWidget(feedback_input)
        
#         def submit():
#             selected_btn = rating_group.checkedButton()
#             if not selected_btn:
#                 QMessageBox.warning(dialog, "Error", "Select rating")
#                 return
#             rating_value = rating_group.id(selected_btn)
#             self.db.add_rating(self.user_id, app['user_id'], rating_value, feedback_input.toPlainText(), 
#                               'employer_to_seeker', app['application_id'])
#             QMessageBox.information(dialog, "Success", "Rating submitted")
#             dialog.accept()
        
#         submit_btn = QPushButton("Submit")
#         submit_btn.clicked.connect(submit)
#         layout.addWidget(submit_btn)
        
#         dialog.exec_()
    
#     # ============ WINDOW OPENING METHODS ============
#     def open_company_profile(self):
#         try:
#             self.profile_win = EmployerProfileWindow(self.db, self.user_id)
#             self.profile_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open profile: {str(err)}")
    
#     def open_analytics(self):
#         try:
#             self.analytics_win = AnalyticsWindow(self.db, self.employer_id)
#             self.analytics_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open analytics: {str(err)}")
    
#     def open_messages(self):
#         try:
#             self.messages_win = MessagesWindow(self.db, self.user_id)
#             self.messages_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open messages: {str(err)}")
    
#     def view_interviews(self):
#         try:
#             self.interview_win = InterviewWindow(self.db, self.user_id, 'employer')
#             self.interview_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open interviews: {str(err)}")
    
#     def load_notifications(self):
#         try:
#             notifications = self.db.get_notifications(self.user_id, unread_only=True)
#             if notifications:
#                 for notif in notifications[:3]:
#                     QMessageBox.information(self, notif['title'], notif['message'])
#                     self.db.mark_notification_read(notif['notification_id'])
#         except Exception as err:
#             print(f"Notifications error: {err}")
    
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
from messages_window import MessagesWindow
from analytics_window import AnalyticsWindow
from ratings_window import RatingsWindow
from profile_window import EmployerProfileWindow
import shutil, os


class EmployerDashboard(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.employer_id = self.db.get_employer_id(user_id)
        self.setWindowTitle("Employer Dashboard")
        self.setMinimumSize(1000, 700)
        self.resize(1200, 850)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        self.center()
        self.setup_ui()
        self.load_company_profile()
        self.load_my_jobs()
        self.load_applications()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-1200)//2, (sg.height()-850)//2, 1200, 850)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        ml = QVBoxLayout(central)
        ml.setSpacing(0); ml.setContentsMargins(0,0,0,0)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border:none;background:transparent;")
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        cw = QWidget(); cl = QVBoxLayout(cw)
        cl.setSpacing(14); cl.setContentsMargins(20,20,20,20)

        # Header
        hdr = QFrame()
        hdr.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:14px;")
        hdr.setFixedHeight(68)
        hl = QHBoxLayout(hdr); hl.setContentsMargins(16,0,16,0)
        t = QLabel("🏢 EMPLOYER DASHBOARD")
        t.setFont(QFont("Arial", 19, QFont.Bold))
        t.setStyleSheet(f"color:{COLORS['accent']};")
        hl.addWidget(t); hl.addStretch()
        
        for lbl, slot, bg in [
            ("👤 PROFILE",    self.open_company_profile, COLORS['info']),
            ("📊 ANALYTICS",  self.open_analytics,       COLORS['secondary']),
            ("💬 MESSAGES",   self.open_messages,         COLORS['info']),
            ("📅 INTERVIEWS", self.view_interviews,       COLORS['secondary']),
            ("🚪 LOGOUT",     self.logout,                COLORS['error']),
        ]:
            b = QPushButton(lbl); b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(f"background-color:{bg};color:white;padding:8px 14px;border-radius:8px;font-weight:bold;font-size:12px;")
            b.clicked.connect(slot); hl.addWidget(b)
        cl.addWidget(hdr)

        # Stats
        sf = QFrame(); sl = QHBoxLayout(sf); sl.setSpacing(16)
        self.jobs_card        = self._stat("Total Jobs",   "0")
        self.apps_card        = self._stat("Applications", "0")
        self.shortlisted_card = self._stat("Shortlisted",  "0")
        self.hired_card       = self._stat("Hired",        "0")
        for c in [self.jobs_card,self.apps_card,self.shortlisted_card,self.hired_card]:
            sl.addWidget(c)
        cl.addWidget(sf)

        def _lbl(t): l=QLabel(t); l.setStyleSheet("font-size:13px;"); return l
        def _inp(ph):
            w=QLineEdit(); w.setPlaceholderText(ph)
            w.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
            w.setMinimumHeight(34); return w

        # Company Profile Section
        pg = QGroupBox("🏢 UPDATE COMPANY PROFILE")
        pg.setStyleSheet(f"QGroupBox{{font-weight:bold;font-size:14px;border:2px solid {COLORS['secondary']};border-radius:10px;margin-top:10px;padding-top:10px;}}QGroupBox::title{{subcontrol-origin:margin;left:20px;padding:0 5px;}}")
        pgl = QGridLayout(pg); pgl.setSpacing(10); pgl.setContentsMargins(15,20,15,15)

        self.company_name_input = _inp("Company Name")
        self.industry_input     = _inp("Industry")
        self.location_input     = _inp("City, State")
        self.phone_input        = _inp("Contact Phone")
        self.website_input      = _inp("https://www.company.com")
        self.company_size_input = QComboBox()
        self.company_size_input.addItems(["1-10","11-50","51-200","201-500","500+"])
        self.company_size_input.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.founded_year_input = _inp("e.g. 2010")
        self.logo_input         = _inp("Logo Path/URL")
        self.twitter_input      = _inp("Twitter URL")
        self.linkedin_input     = _inp("LinkedIn URL")
        self.desc_input = QTextEdit(); self.desc_input.setPlaceholderText("Company Description")
        self.desc_input.setMinimumHeight(60); self.desc_input.setMaximumHeight(80)
        self.desc_input.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")

        pgl.addWidget(_lbl("Company Name:"),0,0); pgl.addWidget(self.company_name_input,0,1,1,3)
        pgl.addWidget(_lbl("Industry:"),1,0);     pgl.addWidget(self.industry_input,1,1,1,3)
        pgl.addWidget(_lbl("Location:"),2,0);     pgl.addWidget(self.location_input,2,1)
        pgl.addWidget(_lbl("Phone:"),2,2);        pgl.addWidget(self.phone_input,2,3)
        pgl.addWidget(_lbl("Website:"),3,0);      pgl.addWidget(self.website_input,3,1)
        pgl.addWidget(_lbl("Company Size:"),3,2); pgl.addWidget(self.company_size_input,3,3)
        pgl.addWidget(_lbl("Founded Year:"),4,0); pgl.addWidget(self.founded_year_input,4,1)
        pgl.addWidget(_lbl("Logo URL:"),4,2);     pgl.addWidget(self.logo_input,4,3)
        pgl.addWidget(_lbl("Twitter:"),5,0);      pgl.addWidget(self.twitter_input,5,1)
        pgl.addWidget(_lbl("LinkedIn:"),5,2);     pgl.addWidget(self.linkedin_input,5,3)
        pgl.addWidget(_lbl("Description:"),6,0);  pgl.addWidget(self.desc_input,6,1,1,3)
        upd = QPushButton("💾 UPDATE COMPANY PROFILE")
        upd.setStyleSheet(f"background-color:{COLORS['primary']};color:white;padding:10px;border-radius:8px;font-weight:bold;")
        upd.clicked.connect(self.update_company_profile); pgl.addWidget(upd,7,0,1,4)
        cl.addWidget(pg)

        # Post Job Section
        jg = QGroupBox("📢 POST NEW JOB VACANCY"); jg.setStyleSheet(pg.styleSheet())
        jgl = QGridLayout(jg); jgl.setSpacing(10); jgl.setContentsMargins(15,20,15,15)
        self.job_title    = _inp("Job Title")
        self.job_location = _inp("Location")
        self.salary_min   = _inp("Min Salary")
        self.salary_max   = _inp("Max Salary")
        self.job_type = QComboBox()
        self.job_type.addItems(["Full-time","Part-time","Contract","Remote","Internship","Freelance"])
        self.job_type.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.exp_required    = _inp("e.g. 2+ years")
        self.category        = _inp("e.g. Engineering, Marketing, Sales")
        self.skills_required = _inp("Python, SQL, React, etc.")
        self.is_featured = QCheckBox("⭐ Featured Job (Paid Listing - More Visibility)")
        self.job_desc = QTextEdit(); self.job_desc.setPlaceholderText("Job Description")
        self.job_desc.setMinimumHeight(70); self.job_desc.setMaximumHeight(80)
        self.job_desc.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        self.job_req = QTextEdit(); self.job_req.setPlaceholderText("Requirements")
        self.job_req.setMinimumHeight(70); self.job_req.setMaximumHeight(80)
        self.job_req.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;")
        
        jgl.addWidget(_lbl("Job Title:"),0,0);       jgl.addWidget(self.job_title,0,1,1,3)
        jgl.addWidget(_lbl("Location:"),1,0);        jgl.addWidget(self.job_location,1,1,1,3)
        jgl.addWidget(_lbl("Min Salary:"),2,0);      jgl.addWidget(self.salary_min,2,1)
        jgl.addWidget(_lbl("Max Salary:"),2,2);      jgl.addWidget(self.salary_max,2,3)
        jgl.addWidget(_lbl("Job Type:"),3,0);        jgl.addWidget(self.job_type,3,1)
        jgl.addWidget(_lbl("Experience Required:"),3,2); jgl.addWidget(self.exp_required,3,3)
        jgl.addWidget(_lbl("Category:"),4,0);        jgl.addWidget(self.category,4,1,1,3)
        jgl.addWidget(_lbl("Skills Required:"),5,0); jgl.addWidget(self.skills_required,5,1,1,3)
        jgl.addWidget(self.is_featured,6,0,1,4)
        jgl.addWidget(_lbl("Description:"),7,0);     jgl.addWidget(self.job_desc,7,1,1,3)
        jgl.addWidget(_lbl("Requirements:"),8,0);    jgl.addWidget(self.job_req,8,1,1,3)
        post_btn = QPushButton("📤 POST JOB")
        post_btn.setStyleSheet(f"background-color:{COLORS['accent']};color:{COLORS['primary']};padding:12px;border-radius:8px;font-weight:bold;font-size:14px;")
        post_btn.clicked.connect(self.post_job); jgl.addWidget(post_btn,9,0,1,4)
        cl.addWidget(jg)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"QTabWidget::pane{{background:{COLORS['background']};border:none;}}QTabBar::tab{{background:{COLORS['card']};color:{COLORS['primary']};padding:10px 24px;margin:4px;border-radius:8px;font-weight:bold;}}QTabBar::tab:selected{{background:{COLORS['secondary']};color:white;}}")

        # My Jobs Tab
        mjt=QWidget(); mjl=QVBoxLayout(mjt)
        self.jobs_list = self._lw(); mjl.addWidget(self.jobs_list)
        jbl=QHBoxLayout()
        for lbl,slot,bg,fg in [("✏️ Edit Job",self.edit_job,COLORS['accent'],COLORS['primary']),("🔁 Close/Reopen Job",self.close_job,COLORS['error'],"white"),("🔄 Refresh",self.load_my_jobs,COLORS['secondary'],"white")]:
            b=QPushButton(lbl); b.setStyleSheet(f"background-color:{bg};color:{fg};padding:9px;border-radius:8px;font-weight:bold;"); b.clicked.connect(slot); jbl.addWidget(b)
        mjl.addLayout(jbl); self.tabs.addTab(mjt,"📋 My Jobs")

        # Applications Tab
        apt=QWidget(); apl=QVBoxLayout(apt)
        ff=QFrame(); ff.setStyleSheet(f"background-color:{COLORS['card']};border-radius:10px;padding:8px;")
        fl=QHBoxLayout(ff)
        fl.addWidget(QLabel("🔍 Filter by Skill/Name/Exp/Cert:"))
        self.skill_filter=QLineEdit(); self.skill_filter.setPlaceholderText("Enter skill, name, experience (e.g., 5 years), or certification...")
        self.skill_filter.setStyleSheet("padding:7px;border-radius:7px;border:1px solid #14213D;"); fl.addWidget(self.skill_filter)
        for lbl,slot,bg in [("Apply Filter",self.filter_applications,COLORS['secondary']),("Clear",self.clear_filter,COLORS['error'])]:
            b=QPushButton(lbl); b.setStyleSheet(f"background-color:{bg};color:white;padding:7px 14px;border-radius:7px;font-weight:bold;"); b.clicked.connect(slot); fl.addWidget(b)
        apl.addWidget(ff)
        self.apps_list = self._lw(); apl.addWidget(self.apps_list)
        
        # Job Filter for Applications
        job_filter_frame = QFrame()
        job_filter_frame.setStyleSheet(f"background-color:{COLORS['card']};border-radius:10px;padding:8px;margin-top:5px;")
        job_filter_layout = QHBoxLayout(job_filter_frame)
        job_filter_layout.addWidget(QLabel("📂 Filter by Job:"))
        self.job_filter_combo = QComboBox()
        self.job_filter_combo.addItem("-- All Jobs --", None)
        self.job_filter_combo.setStyleSheet("padding:7px;border-radius:7px;border:1px solid #14213D;min-width:200px;")
        self.job_filter_combo.currentIndexChanged.connect(self.filter_applications_by_job)
        job_filter_layout.addWidget(self.job_filter_combo)
        job_filter_layout.addStretch()
        apl.addWidget(job_filter_frame)
        
        abl=QHBoxLayout(); abl.setSpacing(8)
        for lbl,slot,bg,fg in [("📥 Download Resume",self.download_resume,COLORS['secondary'],"white"),("📅 Schedule Interview",self.schedule_interview,COLORS['success'],"white"),("⭐ Rate Candidate",self.rate_candidate,COLORS['warning'],COLORS['primary'])]:
            b=QPushButton(lbl); b.setStyleSheet(f"background-color:{bg};color:{fg};padding:8px 12px;border-radius:8px;font-weight:bold;"); b.clicked.connect(slot); abl.addWidget(b)
        self.status_combo=QComboBox(); self.status_combo.addItems(["Applied","Reviewed","Shortlisted","Interview","Hired","Rejected"])
        self.status_combo.setStyleSheet("padding:7px;border-radius:7px;border:1px solid #14213D;")
        abl.addWidget(QLabel("Update Status:")); abl.addWidget(self.status_combo)
        ub=QPushButton("Update"); ub.setStyleSheet(f"background-color:{COLORS['accent']};color:{COLORS['primary']};padding:8px 15px;border-radius:8px;font-weight:bold;"); ub.clicked.connect(self.update_status); abl.addWidget(ub)
        apl.addLayout(abl); self.tabs.addTab(apt,"📌 Applications")

        # Interviews tab
        ivt=QWidget(); ivl=QVBoxLayout(ivt)
        ivb=QPushButton("📅 View All Interviews"); ivb.setStyleSheet(f"background-color:{COLORS['primary']};color:white;padding:15px;border-radius:8px;font-size:14px;"); ivb.clicked.connect(self.view_interviews); ivl.addWidget(ivb); ivl.addStretch()
        self.tabs.addTab(ivt,"📅 Interviews")

        cl.addWidget(self.tabs); cl.addStretch()
        scroll.setWidget(cw); ml.addWidget(scroll)
        
        # Load job filter
        self.load_job_filter()

    def load_job_filter(self):
        """Load jobs into filter combo box"""
        self.job_filter_combo.clear()
        self.job_filter_combo.addItem("-- All Jobs --", None)
        jobs = self.db.get_jobs_by_employer(self.employer_id)
        for job in jobs:
            self.job_filter_combo.addItem(f"{job['title']} ({job.get('location','')})", job['job_id'])

    def filter_applications_by_job(self):
        """Filter applications by selected job"""
        selected_job_id = self.job_filter_combo.currentData()
        self.apps_list.clear()
        
        apps = self.db.get_applications_for_employer(self.employer_id)
        
        # Filter by job if selected
        if selected_job_id:
            apps = [app for app in apps if app.get('job_id') == selected_job_id]
        
        if not apps:
            self.apps_list.addItem("No applications for this job.")
            return
            
        for app in apps:
            self._add_app_item(app)
        
        # Update counts for filtered view
        self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))

    def load_company_profile(self):
        c = self.db.get_employer_profile(self.user_id)
        if not c: return
        self.company_name_input.setText(c.get('company_name',''))
        self.industry_input.setText(c.get('industry',''))
        self.location_input.setText(c.get('location',''))
        self.phone_input.setText(c.get('contact_phone',''))
        self.website_input.setText(c.get('website_url','') or '')
        self.logo_input.setText(c.get('logo_path','') or '')
        self.desc_input.setPlainText(c.get('company_description','') or '')
        self.twitter_input.setText(c.get('twitter_url','') or '')
        self.linkedin_input.setText(c.get('linkedin_url','') or '')
        idx = self.company_size_input.findText(c.get('company_size','') or '')
        if idx >= 0: self.company_size_input.setCurrentIndex(idx)
        if c.get('founded_year'): self.founded_year_input.setText(str(c['founded_year']))

    def update_company_profile(self):
        if not self.company_name_input.text().strip():
            QMessageBox.warning(self,"Validation","Company name is required."); return
        ok = self.db.update_employer_profile(
            self.employer_id,
            self.company_name_input.text(), self.industry_input.text(),
            self.location_input.text(), self.phone_input.text(),
            self.website_input.text(), self.company_size_input.currentText(),
            self.founded_year_input.text() if self.founded_year_input.text() else None,
            self.desc_input.toPlainText(), self.logo_input.text(),
            self.twitter_input.text(), self.linkedin_input.text(), ""
        )
        if ok: QMessageBox.information(self,"✅ Success","Company profile updated successfully!")
        else:  QMessageBox.warning(self,"Error","Failed to update profile.")

    def post_job(self):
        title=self.job_title.text().strip(); loc=self.job_location.text().strip()
        desc=self.job_desc.toPlainText().strip(); req=self.job_req.toPlainText().strip()
        if not title or not loc or not desc or not req:
            QMessageBox.warning(self,"Validation","Title, Location, Description and Requirements are required."); return
        try:
            s_min=int(self.salary_min.text()) if self.salary_min.text().strip() else None
            s_max=int(self.salary_max.text()) if self.salary_max.text().strip() else None
        except ValueError:
            QMessageBox.warning(self,"Error","Salary must be numeric."); return
        jid=self.db.post_job(self.employer_id,title,desc,req,loc,s_min,s_max,
            self.job_type.currentText(),1 if self.is_featured.isChecked() else 0,
            self.exp_required.text(),"",self.category.text(),self.skills_required.text())
        if jid:
            QMessageBox.information(self,"✅ Success","Job posted successfully!")
            for w in [self.job_title,self.job_location,self.salary_min,self.salary_max,
                      self.exp_required,self.category,self.skills_required]: w.clear()
            self.job_desc.clear(); self.job_req.clear(); self.is_featured.setChecked(False)
            self.load_my_jobs(); self.update_stats(); self.load_job_filter(); self.tabs.setCurrentIndex(0)
        else: QMessageBox.warning(self,"Error","Failed to post job.")

    def load_my_jobs(self):
        self.jobs_list.clear()
        for job in self.db.get_jobs_by_employer(self.employer_id):
            star="⭐ " if job.get('is_featured') else ""
            status="✅ Active" if job.get('is_active') else "🔴 Closed"
            text=f"{star}{job['title']} - {job.get('location','')} | {status} | Apps: {job.get('total_applications',0)}"
            item=QListWidgetItem(text); item.setData(Qt.UserRole,job); self.jobs_list.addItem(item)
        self.update_stats()
        self.load_job_filter()

    def load_applications(self):
        self.apps_list.clear()
        apps=self.db.get_applications_for_employer(self.employer_id)
        if not apps:
            self.apps_list.addItem("No applications received yet.")
            for c in [self.apps_card,self.shortlisted_card,self.hired_card]:
                c.layout().itemAt(0).widget().setText("0")
            return
        self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))
        self.shortlisted_card.layout().itemAt(0).widget().setText(str(sum(1 for a in apps if a.get('app_status','')=='Shortlisted')))
        self.hired_card.layout().itemAt(0).widget().setText(str(sum(1 for a in apps if a.get('app_status','')=='Hired')))
        for app in apps: self._add_app_item(app)

    def _get_extra(self, seeker_id):
        try:
            cur=self.db.conn.cursor()
            cur.execute("SELECT experience_years,certifications FROM job_seekers WHERE seeker_id=%s",(seeker_id,))
            r=cur.fetchone(); cur.close()
            if r: return r.get('experience_years',0), r.get('certifications','') or ''
        except: pass
        return 0,''

    def _add_app_item(self, app):
        status=app.get('app_status','Applied')
        skills=(app.get('skills') or 'No skills listed')[:50]
        exp,cert=self._get_extra(app.get('seeker_id'))
        text=(f"{app.get('title','')}\n"
              f"  👤 {app.get('first_name','')} {app.get('last_name','')}"
              f"{' | Exp: '+str(exp)+' yrs' if exp else ''}"
              f"{' | Cert: '+cert[:30] if cert else ''}\n"
              f"  📊 Status: {status} | 🎯 Skills: {skills}")
        item=QListWidgetItem(text); item.setData(Qt.UserRole,app); self.apps_list.addItem(item)

    def filter_applications(self):
        term=self.skill_filter.text().strip().lower()
        selected_job_id = self.job_filter_combo.currentData()
        if not term and not selected_job_id:
            self.load_applications(); return
        self.apps_list.clear(); count=0
        apps = self.db.get_applications_for_employer(self.employer_id)
        # Filter by job first
        if selected_job_id:
            apps = [app for app in apps if app.get('job_id') == selected_job_id]
        for app in apps:
            exp,cert=self._get_extra(app.get('seeker_id'))
            fields=[app.get('skills',''),app.get('first_name',''),app.get('last_name',''),
                    app.get('title',''),app.get('email',''),cert,str(int(exp)),f"{exp} year",f"{exp} years"]
            if not term or any(term in str(f).lower() for f in fields):
                self._add_app_item(app); count+=1
        if count==0 and term:
            self.apps_list.addItem(f"No applications found matching '{term}'.")
        elif count==0 and selected_job_id:
            self.apps_list.addItem("No applications for this job.")

    def clear_filter(self):
        self.skill_filter.clear()
        self.job_filter_combo.setCurrentIndex(0)
        self.load_applications()

    def update_stats(self):
        jobs=self.db.get_jobs_by_employer(self.employer_id)
        self.jobs_card.layout().itemAt(0).widget().setText(str(len(jobs)))
        apps=self.db.get_applications_for_employer(self.employer_id)
        self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))
        self.shortlisted_card.layout().itemAt(0).widget().setText(str(sum(1 for a in apps if a.get('app_status','')=='Shortlisted')))
        self.hired_card.layout().itemAt(0).widget().setText(str(sum(1 for a in apps if a.get('app_status','')=='Hired')))

    def edit_job(self):
        item=self.jobs_list.currentItem()
        if not item: QMessageBox.warning(self,"Error","Select a job first."); return
        job=item.data(Qt.UserRole)
        if not job.get('is_active'): QMessageBox.warning(self,"Error","Cannot edit a closed job."); return
        d=QDialog(self); d.setWindowTitle("Edit Job"); d.setMinimumSize(500,420)
        d.setStyleSheet(f"background-color:{COLORS['background']};")
        lay=QVBoxLayout(d); lay.setSpacing(10); lay.setContentsMargins(22,22,22,22)
        def ei(v): w=QLineEdit(str(v or '')); w.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;"); return w
        lay.addWidget(QLabel("Job Title:")); ti=ei(job.get('title')); lay.addWidget(ti)
        lay.addWidget(QLabel("Location:")); li=ei(job.get('location')); lay.addWidget(li)
        lay.addWidget(QLabel("Description:"))
        di=QTextEdit(job.get('description','') or ''); di.setMaximumHeight(80); di.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;"); lay.addWidget(di)
        lay.addWidget(QLabel("Requirements:"))
        ri=QTextEdit(job.get('requirements','') or ''); ri.setMaximumHeight(80); ri.setStyleSheet("padding:8px;border-radius:8px;border:1px solid #14213D;"); lay.addWidget(ri)
        brow=QHBoxLayout()
        def sv():
            if not ti.text().strip(): QMessageBox.warning(d,"Error","Title required."); return
            if self.db.update_job(job['job_id'],ti.text(),di.toPlainText(),ri.toPlainText(),li.text()):
                QMessageBox.information(d,"✅ Saved","Job updated."); d.accept(); self.load_my_jobs()
            else: QMessageBox.warning(d,"Error","Failed to update.")
        sb=QPushButton("💾 SAVE"); sb.setStyleSheet(f"background-color:{COLORS['success']};color:white;padding:10px;border-radius:8px;font-weight:bold;"); sb.clicked.connect(sv); brow.addWidget(sb)
        xb=QPushButton("❌ CANCEL"); xb.setStyleSheet(f"background-color:{COLORS['error']};color:white;padding:10px;border-radius:8px;"); xb.clicked.connect(d.reject); brow.addWidget(xb)
        lay.addLayout(brow); d.exec_()

    def close_job(self):
        item=self.jobs_list.currentItem()
        if not item: QMessageBox.warning(self,"Error","Select a job first."); return
        job=item.data(Qt.UserRole)
        action="reopen" if not job.get('is_active') else "close"
        if QMessageBox.question(self,"Confirm",f"Are you sure you want to {action} this job?",QMessageBox.Yes|QMessageBox.No)==QMessageBox.Yes:
            ok=self.db.reopen_job(job['job_id']) if not job.get('is_active') else self.db.close_job(job['job_id'])
            if ok: QMessageBox.information(self,"✅ Done",f"Job {action}d."); self.load_my_jobs()
            else:  QMessageBox.warning(self,"Error",f"Failed to {action} job.")

    def update_status(self):
        item=self.apps_list.currentItem()
        if not item: QMessageBox.warning(self,"Error","Select an application first."); return
        app=item.data(Qt.UserRole); ns=self.status_combo.currentText()
        if self.db.update_application_status(app['application_id'],ns):
            QMessageBox.information(self,"✅ Updated",f"Status updated to: {ns}"); self.load_applications(); self.skill_filter.clear()
        else: QMessageBox.warning(self,"Error","Failed to update status.")

    def download_resume(self):
        item=self.apps_list.currentItem()
        if not item: QMessageBox.warning(self,"Error","Select an application first."); return
        app=item.data(Qt.UserRole)
        info=self.db.download_resume(app['application_id'],self.employer_id)
        if info and info.get('resume_path') and os.path.exists(info['resume_path']):
            sp,_=QFileDialog.getSaveFileName(self,"Save Resume",f"{info['first_name']}_{info['last_name']}_resume.pdf","PDF Files (*.pdf);;All Files (*)")
            if sp: shutil.copy(info['resume_path'],sp); QMessageBox.information(self,"✅ Downloaded","Resume downloaded successfully!")
        else: QMessageBox.warning(self,"No Resume","This applicant has not uploaded a resume.")

    def schedule_interview(self):
        item = self.apps_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Select an application first.")
            return
        
        app = item.data(Qt.UserRole)
        dialog = QDialog(self)
        dialog.setWindowTitle("Schedule Interview")
        dialog.setMinimumSize(460, 570)
        dialog.setStyleSheet(f"background-color:{COLORS['background']};")
        dialog.setWindowFlags(Qt.Dialog | Qt.WindowCloseButtonHint)
        lay = QVBoxLayout(dialog)
        lay.setSpacing(12)
        lay.setContentsMargins(24, 24, 24, 24)

        # Candidate info
        hf = QFrame()
        hf.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:10px;padding:10px;")
        hfl = QVBoxLayout(hf)
        hfl.addWidget(QLabel(f"👤 Candidate: {app.get('first_name','')} {app.get('last_name','')}"))
        hfl.addWidget(QLabel(f"💼 Job: {app.get('title','')}"))
        lay.addWidget(hf)

        # Date picker - FUTURE DATES ONLY
        today = QDate.currentDate()
        lay.addWidget(QLabel("📅 Interview Date:"))
        date_edit = QDateEdit()
        date_edit.setCalendarPopup(True)
        date_edit.setDate(today.addDays(1))
        date_edit.setMinimumDate(today.addDays(1))
        date_edit.setMaximumDate(today.addDays(365))
        date_edit.setDisplayFormat("dd / MM / yyyy")
        date_edit.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(date_edit)

        date_warn = QLabel("")
        date_warn.setStyleSheet("color:#C62828;font-size:11px;")
        date_warn.setWordWrap(True)
        lay.addWidget(date_warn)

        def validate_date():
            if date_edit.date() <= today:
                date_edit.setDate(today.addDays(1))
                date_warn.setText("⚠ Cannot select past or today's date. Please choose a future date.")
            else:
                date_warn.setText("")

        date_edit.dateChanged.connect(validate_date)

        lay.addWidget(QLabel("⏰ Interview Time:"))
        time_edit = QTimeEdit()
        time_edit.setTime(QTime(10, 0))
        time_edit.setDisplayFormat("hh:mm AP")
        time_edit.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(time_edit)

        lay.addWidget(QLabel("⏱️ Duration (minutes):"))
        dur_cb = QComboBox()
        dur_cb.addItems(["30", "45", "60", "90", "120"])
        dur_cb.setCurrentText("60")
        dur_cb.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(dur_cb)

        lay.addWidget(QLabel("📞 Interview Type:"))
        type_cb = QComboBox()
        type_cb.addItems(["Online", "In-person", "Phone"])
        type_cb.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(type_cb)

        link = QLineEdit()
        link.setPlaceholderText("Meeting link (for Online)")
        link.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(link)

        addr = QLineEdit()
        addr.setPlaceholderText("Address (for In-person)")
        addr.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(addr)

        lay.addWidget(QLabel("👨‍💼 Interviewer Name:"))
        intvr = QLineEdit()
        intvr.setPlaceholderText("Optional")
        intvr.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(intvr)

        btn_row = QHBoxLayout()

        def _schedule():
            if date_edit.date() <= today:
                QMessageBox.warning(dialog, "Invalid Date", 
                    "Please select a future date (tomorrow or later).\nInterviews cannot be scheduled in the past.")
                date_edit.setDate(today.addDays(1))
                return

            iv = self.db.schedule_interview(
                app['application_id'],
                date_edit.date().toString("yyyy-MM-dd"),
                time_edit.time().toString("HH:mm:ss"),
                int(dur_cb.currentText()),
                type_cb.currentText(),
                link.text(),
                addr.text(),
                intvr.text()
            )
            if iv:
                display_date = date_edit.date().toString("dd MMMM yyyy")
                QMessageBox.information(dialog, "✅ Scheduled",
                    f"Interview scheduled!\n\n"
                    f"📅 {display_date}  ⏰ {time_edit.time().toString('hh:mm AP')}\n"
                    f"📞 {type_cb.currentText()}  |  ⏱️ {dur_cb.currentText()} min")
                dialog.accept()
                self.load_applications()
            else:
                QMessageBox.warning(dialog, "Error", "Failed to schedule interview.")

        sb = QPushButton("📅 Schedule Interview")
        sb.setFixedHeight(44)
        sb.setCursor(Qt.PointingHandCursor)
        sb.setStyleSheet(f"background-color:{COLORS['success']};color:white;border-radius:9px;font-weight:bold;")
        sb.clicked.connect(_schedule)
        btn_row.addWidget(sb)

        xb = QPushButton("Cancel")
        xb.setFixedHeight(44)
        xb.setStyleSheet(f"background-color:{COLORS['error']};color:white;border-radius:9px;font-weight:bold;")
        xb.clicked.connect(dialog.reject)
        btn_row.addWidget(xb)

        lay.addLayout(btn_row)
        dialog.exec_()

    def rate_candidate(self):
        item=self.apps_list.currentItem()
        if not item: QMessageBox.warning(self,"Error","Select an application first."); return
        app=item.data(Qt.UserRole)
        suid=app.get('seeker_user_id')
        if not suid:
            try:
                cur=self.db.conn.cursor()
                cur.execute("SELECT u.user_id FROM applications a JOIN job_seekers js ON a.seeker_id=js.seeker_id JOIN users u ON js.user_id=u.user_id WHERE a.application_id=%s",(app['application_id'],))
                r=cur.fetchone(); cur.close()
                if r: suid=r['user_id']
            except: pass
        if not suid: QMessageBox.warning(self,"Error","Could not find candidate information."); return
        d=QDialog(self); d.setWindowTitle("Rate Candidate"); d.setFixedSize(460,460)
        d.setStyleSheet(f"background-color:{COLORS['background']};")
        lay=QVBoxLayout(d); lay.setSpacing(14); lay.setContentsMargins(26,26,26,26)
        ih=QLabel(f"⭐ Rate  {app.get('first_name','')} {app.get('last_name','')}"); ih.setFont(QFont("Arial",14,QFont.Bold)); ih.setStyleSheet(f"color:{COLORS['primary']};"); ih.setAlignment(Qt.AlignCenter); lay.addWidget(ih)
        jh=QLabel(f"Position: {app.get('title','Unknown')}"); jh.setStyleSheet(f"color:{COLORS['secondary']};"); jh.setAlignment(Qt.AlignCenter); lay.addWidget(jh)
        rg=QButtonGroup(); rl=QHBoxLayout()
        for i in range(1,6):
            b=QPushButton("★" if i==3 else "☆"); b.setFixedSize(52,52); b.setFont(QFont("Arial",22))
            b.setStyleSheet(f"QPushButton{{background:{COLORS['background']};border:2px solid {COLORS['secondary']};border-radius:26px;}}QPushButton:checked{{background:{COLORS['accent']};color:{COLORS['primary']};}}")
            b.setCheckable(True); rg.addButton(b,i); rl.addWidget(b)
        rl.addStretch(); lay.addLayout(rl)
        lay.addWidget(QLabel("📝 Feedback (required):"))
        fb=QTextEdit(); fb.setPlaceholderText("Share your feedback about this candidate..."); fb.setMaximumHeight(110)
        fb.setStyleSheet("background:white;border-radius:8px;padding:8px;border:1px solid #14213D;"); lay.addWidget(fb)
        brow=QHBoxLayout()
        def _sub():
            sel=rg.checkedButton()
            if not sel: QMessageBox.warning(d,"Error","Please select a rating."); return
            if not fb.toPlainText().strip(): QMessageBox.warning(d,"Error","Please write feedback."); return
            ok=self.db.add_rating(self.user_id,suid,rg.id(sel),fb.toPlainText(),'employer_to_seeker',app['application_id'])
            if ok: QMessageBox.information(d,"✅ Submitted","Rating submitted successfully!"); d.accept()
            else:  QMessageBox.warning(d,"Error","Failed to submit rating.")
        sb=QPushButton("Submit Rating"); sb.setStyleSheet(f"background-color:{COLORS['accent']};color:{COLORS['primary']};padding:12px;border-radius:8px;font-weight:bold;"); sb.clicked.connect(_sub); brow.addWidget(sb)
        xb=QPushButton("Cancel"); xb.setStyleSheet(f"background-color:{COLORS['error']};color:white;padding:12px;border-radius:8px;"); xb.clicked.connect(d.reject); brow.addWidget(xb)
        lay.addLayout(brow); d.exec_()

    def open_company_profile(self):
        try: self.profile_win=EmployerProfileWindow(self.db,self.user_id); self.profile_win.show()
        except Exception as e: QMessageBox.warning(self,"Error",str(e))

    def open_analytics(self):
        try: self.analytics_win=AnalyticsWindow(self.db,self.employer_id); self.analytics_win.show()
        except Exception as e: QMessageBox.warning(self,"Error",str(e))

    def open_messages(self):
        try: self.messages_win=MessagesWindow(self.db,self.user_id); self.messages_win.show()
        except Exception as e: QMessageBox.warning(self,"Error",str(e))

    def view_interviews(self):
        try: self.interview_win=InterviewWindow(self.db,self.user_id,'employer'); self.interview_win.show()
        except Exception as e: QMessageBox.warning(self,"Error",str(e))

    def logout(self):
        self.close()
        from login_window import LoginWindow
        self.login_win=LoginWindow(); self.login_win.show()

    @staticmethod
    def _stat(label, value):
        card=QFrame(); card.setMinimumWidth(130)
        card.setStyleSheet("QFrame{background-color:white;border-radius:12px;}")
        lay=QVBoxLayout(card); lay.setContentsMargins(14,10,14,10)
        vl=QLabel(value); vl.setFont(QFont("Arial",22,QFont.Bold))
        vl.setStyleSheet(f"color:{COLORS['accent']};"); vl.setAlignment(Qt.AlignCenter); lay.addWidget(vl)
        nl=QLabel(label); nl.setStyleSheet(f"color:{COLORS['primary']};font-size:11px;")
        nl.setAlignment(Qt.AlignCenter); nl.setWordWrap(True); lay.addWidget(nl)
        return card

    @staticmethod
    def _lw():
        lw=QListWidget()
        lw.setStyleSheet(f"QListWidget{{background-color:{COLORS['card']};border-radius:10px;padding:8px;}}QListWidget::item{{background-color:white;margin:4px;padding:12px;border-radius:8px;border-left:4px solid {COLORS['accent']};}}QListWidget::item:selected{{background-color:{COLORS['accent']};color:{COLORS['primary']};}}")
        return lw