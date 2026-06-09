# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# from interview_window import InterviewWindow
# from messages_window import MessagesWindow

# class RecruiterDashboard(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.employer_id = self.db.get_employer_id(user_id)
        
#         self.setWindowTitle("Recruiter Dashboard")
#         self.setMinimumSize(1000, 700)
#         self.resize(1100, 750)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.center()
#         self.setup_ui()
#         self.load_jobs()
#         self.load_applications()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 1100) // 2
#         y = (screen.height() - 750) // 2
#         self.setGeometry(x, y, 1100, 750)
    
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
        
#         title = QLabel("🎯 RECRUITER DASHBOARD")
#         title.setFont(QFont("Arial", 20, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['accent']};")
#         header_layout.addWidget(title)
        
#         header_layout.addStretch()
        
#         messages_btn = QPushButton("💬 MESSAGES")
#         messages_btn.setStyleSheet(f"background-color: {COLORS['info']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         messages_btn.clicked.connect(self.open_messages)
#         header_layout.addWidget(messages_btn)
        
#         logout_btn = QPushButton("LOGOUT")
#         logout_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         logout_btn.clicked.connect(self.logout)
#         header_layout.addWidget(logout_btn)
        
#         content_layout.addWidget(header)
        
#         # Stats Cards
#         stats_frame = QFrame()
#         stats_layout = QHBoxLayout(stats_frame)
#         stats_layout.setSpacing(15)
        
#         self.jobs_card = self.create_stat_card("Jobs Posted", "0")
#         stats_layout.addWidget(self.jobs_card)
        
#         self.apps_card = self.create_stat_card("Applications", "0")
#         stats_layout.addWidget(self.apps_card)
        
#         self.shortlisted_card = self.create_stat_card("Shortlisted", "0")
#         stats_layout.addWidget(self.shortlisted_card)
        
#         content_layout.addWidget(stats_frame)
        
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
#             QGroupBox::title {{
#                 subcontrol-origin: margin;
#                 left: 20px;
#                 padding: 0 5px 0 5px;
#             }}
#         """)
#         post_layout = QGridLayout(post_group)
#         post_layout.setSpacing(10)
#         post_layout.setContentsMargins(15, 20, 15, 15)
        
#         # Job Title
#         post_layout.addWidget(QLabel("Job Title:"), 0, 0)
#         self.job_title = QLineEdit()
#         self.job_title.setPlaceholderText("Job Title")
#         self.job_title.setMinimumHeight(35)
#         post_layout.addWidget(self.job_title, 0, 1, 1, 3)
        
#         # Location
#         post_layout.addWidget(QLabel("Location:"), 1, 0)
#         self.job_location = QLineEdit()
#         self.job_location.setPlaceholderText("Location")
#         self.job_location.setMinimumHeight(35)
#         post_layout.addWidget(self.job_location, 1, 1, 1, 3)
        
#         # Salary Range
#         post_layout.addWidget(QLabel("Min Salary:"), 2, 0)
#         self.salary_min = QLineEdit()
#         self.salary_min.setPlaceholderText("Min Salary")
#         self.salary_min.setMinimumHeight(35)
#         post_layout.addWidget(self.salary_min, 2, 1)
        
#         post_layout.addWidget(QLabel("Max Salary:"), 2, 2)
#         self.salary_max = QLineEdit()
#         self.salary_max.setPlaceholderText("Max Salary")
#         self.salary_max.setMinimumHeight(35)
#         post_layout.addWidget(self.salary_max, 2, 3)
        
#         # Job Type
#         post_layout.addWidget(QLabel("Job Type:"), 3, 0)
#         self.job_type = QComboBox()
#         self.job_type.addItems(["Full-time", "Part-time", "Contract", "Remote", "Internship"])
#         self.job_type.setMinimumHeight(35)
#         post_layout.addWidget(self.job_type, 3, 1)
        
#         # Category
#         post_layout.addWidget(QLabel("Category:"), 4, 0)
#         self.category = QLineEdit()
#         self.category.setPlaceholderText("e.g., Engineering, Marketing, Sales")
#         self.category.setMinimumHeight(35)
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
#         self.skills_required.setMinimumHeight(35)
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
        
#         refresh_jobs_btn = QPushButton("🔄 Refresh Jobs")
#         refresh_jobs_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px; border-radius: 8px;")
#         refresh_jobs_btn.clicked.connect(self.load_jobs)
#         jobs_layout.addWidget(refresh_jobs_btn)
        
#         self.tabs.addTab(jobs_tab, "📋 My Jobs")
        
#         # Applications Tab
#         apps_tab = QWidget()
#         apps_layout = QVBoxLayout(apps_tab)
        
#         # Filter Frame - UPDATED (like employer dashboard)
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
        
#         # Status Update Layout
#         status_frame = QFrame()
#         status_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         status_layout = QHBoxLayout(status_frame)
        
#         status_layout.addWidget(QLabel("Update Status:"))
        
#         self.status_combo = QComboBox()
#         self.status_combo.addItems(["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"])
#         self.status_combo.setMinimumHeight(35)
#         status_layout.addWidget(self.status_combo)
        
#         update_btn = QPushButton("Update")
#         update_btn.setStyleSheet(f"background-color: {COLORS['accent']}; color: {COLORS['primary']}; padding: 8px 20px; border-radius: 8px;")
#         update_btn.clicked.connect(self.update_status)
#         status_layout.addWidget(update_btn)
        
#         apps_layout.addWidget(status_frame)
        
#         # Action Buttons
#         action_frame = QFrame()
#         action_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         action_layout = QHBoxLayout(action_frame)
        
#         interview_btn = QPushButton("📅 Schedule Interview")
#         interview_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 8px; border-radius: 8px;")
#         interview_btn.clicked.connect(self.schedule_interview)
#         action_layout.addWidget(interview_btn)
        
#         apps_layout.addWidget(action_frame)
        
#         self.tabs.addTab(apps_tab, "📌 Applications")
        
#         # Candidates Tab
#         candidates_tab = QWidget()
#         candidates_layout = QVBoxLayout(candidates_tab)
        
#         search_frame = QFrame()
#         search_frame.setStyleSheet(f"background-color: {COLORS['card']}; border-radius: 10px; padding: 10px;")
#         search_layout = QHBoxLayout(search_frame)
        
#         self.candidate_search = QLineEdit()
#         self.candidate_search.setPlaceholderText("Search candidates...")
#         self.candidate_search.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         search_layout.addWidget(self.candidate_search)
        
#         search_btn = QPushButton("🔍 Search")
#         search_btn.setStyleSheet(f"background-color: {COLORS['secondary']}; color: white; padding: 8px 20px; border-radius: 8px;")
#         search_btn.clicked.connect(self.search_candidates)
#         search_layout.addWidget(search_btn)
        
#         candidates_layout.addWidget(search_frame)
        
#         self.candidates_list = QListWidget()
#         self.candidates_list.setStyleSheet(f"""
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
#         candidates_layout.addWidget(self.candidates_list)
        
#         self.tabs.addTab(candidates_tab, "👥 Candidates")
        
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
    
#     def post_job(self):
#         title = self.job_title.text()
#         location = self.job_location.text()
#         desc = self.job_desc.toPlainText()
#         req = self.job_req.toPlainText()
        
#         if not title or not location or not desc or not req:
#             QMessageBox.warning(self, "Error", "Please fill all fields")
#             return
        
#         try:
#             salary_min = int(self.salary_min.text()) if self.salary_min.text() else None
#             salary_max = int(self.salary_max.text()) if self.salary_max.text() else None
#         except ValueError:
#             QMessageBox.warning(self, "Error", "Salary must be numbers")
#             return
        
#         skills = self.skills_required.text() if hasattr(self, 'skills_required') else ""
#         category_text = self.category.text() if hasattr(self, 'category') else ""
        
#         job_id = self.db.post_job(
#             self.employer_id, title, desc, req, location,
#             salary_min, salary_max, self.job_type.currentText(),
#             1 if self.is_featured.isChecked() else 0,
#             "", "", category_text, skills
#         )
        
#         if job_id:
#             QMessageBox.information(self, "Success", "Job posted!")
#             self.job_title.clear()
#             self.job_location.clear()
#             self.salary_min.clear()
#             self.salary_max.clear()
#             self.job_desc.clear()
#             self.job_req.clear()
#             self.category.clear()
#             self.skills_required.clear()
#             self.is_featured.setChecked(False)
#             self.load_jobs()
#             self.tabs.setCurrentIndex(0)
#         else:
#             QMessageBox.warning(self, "Error", "Failed to post job")
    
#     def load_jobs(self):
#         self.jobs_list.clear()
#         jobs = self.db.get_jobs_by_employer(self.employer_id)
#         self.jobs_card.layout().itemAt(0).widget().setText(str(len(jobs)))
        
#         for job in jobs:
#             featured = "⭐ " if job['is_featured'] else ""
#             status = "Active" if job['is_active'] else "Closed"
#             text = f"{featured}{job['title']} - {job['location']} | {status} | Apps: {job.get('total_applications', 0)}"
#             item = QListWidgetItem(text)
#             item.setData(Qt.UserRole, job)
#             self.jobs_list.addItem(item)
    
#     def load_applications(self):
#         """Load all applications with experience and certifications"""
#         self.apps_list.clear()
#         apps = self.db.get_applications_for_employer(self.employer_id)
#         self.apps_card.layout().itemAt(0).widget().setText(str(len(apps)))
        
#         shortlisted = sum(1 for app in apps if app.get('app_status', app.get('status', '')) == 'Shortlisted')
#         self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        
#         for app in apps:
#             status = app.get('app_status', app.get('status', 'Applied'))
#             app_skills = app.get('skills', '')
#             if app_skills is None:
#                 app_skills = 'No skills listed'
            
#             # Get experience and certifications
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
            
#             text = f"{app['title']}\n👤 {app['first_name']} {app['last_name']}{exp_display}{cert_display}\n📊 Status: {status} | Skills: {app_skills[:50]}"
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
#                 if search_term in experience_str or search_term in experience_str_alt:
#                     match_found = True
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
    
#     def update_status(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
#         new_status = self.status_combo.currentText()
        
#         if self.db.update_application_status(app['application_id'], new_status):
#             QMessageBox.information(self, "Success", f"Status updated to {new_status}")
#             self.load_applications()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to update status")
    
#     def schedule_interview(self):
#         selected = self.apps_list.currentRow()
#         if selected == -1:
#             QMessageBox.warning(self, "Error", "Select an application first")
#             return
        
#         app = self.apps_list.currentItem().data(Qt.UserRole)
        
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Schedule Interview")
#         dialog.setMinimumSize(450, 500)
#         dialog.setStyleSheet(f"background-color: {COLORS['background']};")
#         layout = QVBoxLayout(dialog)
#         layout.setSpacing(15)
#         layout.setContentsMargins(25, 25, 25, 25)
        
#         layout.addWidget(QLabel(f"<b>Candidate:</b> {app['first_name']} {app['last_name']}"))
#         layout.addWidget(QLabel(f"<b>Job:</b> {app['title']}"))
        
#         layout.addWidget(QLabel("Interview Date:"))
#         date_edit = QDateEdit()
#         date_edit.setCalendarPopup(True)
#         date_edit.setDate(QDate.currentDate().addDays(3))
#         date_edit.setMinimumDate(QDate.currentDate())
#         date_edit.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(date_edit)
        
#         layout.addWidget(QLabel("Interview Time:"))
#         time_edit = QTimeEdit()
#         time_edit.setTime(QTime(10, 0))
#         time_edit.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(time_edit)
        
#         layout.addWidget(QLabel("Interview Type:"))
#         type_combo = QComboBox()
#         type_combo.addItems(["Online", "In-person", "Phone"])
#         type_combo.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(type_combo)
        
#         layout.addWidget(QLabel("Meeting Link (for online):"))
#         link_input = QLineEdit()
#         link_input.setPlaceholderText("https://meet.google.com/...")
#         link_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(link_input)
        
#         layout.addWidget(QLabel("Location (for in-person):"))
#         location_input = QLineEdit()
#         location_input.setPlaceholderText("Office address")
#         location_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(location_input)
        
#         layout.addWidget(QLabel("Interviewer Name:"))
#         interviewer_input = QLineEdit()
#         interviewer_input.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         layout.addWidget(interviewer_input)
        
#         def schedule():
#             self.db.schedule_interview(
#                 app['application_id'],
#                 date_edit.date().toString("yyyy-MM-dd"),
#                 time_edit.time().toString("HH:mm:ss"),
#                 60, type_combo.currentText(), link_input.text(),
#                 location_input.text(), interviewer_input.text()
#             )
#             QMessageBox.information(dialog, "Success", "Interview scheduled!")
#             dialog.accept()
#             self.load_applications()
        
#         schedule_btn = QPushButton("Schedule Interview")
#         schedule_btn.setStyleSheet(f"background-color: {COLORS['success']}; color: white; padding: 12px; border-radius: 8px; font-weight: bold;")
#         schedule_btn.clicked.connect(schedule)
#         layout.addWidget(schedule_btn)
        
#         cancel_btn = QPushButton("Cancel")
#         cancel_btn.setStyleSheet(f"background-color: {COLORS['error']}; color: white; padding: 12px; border-radius: 8px;")
#         cancel_btn.clicked.connect(dialog.reject)
#         layout.addWidget(cancel_btn)
        
#         dialog.exec_()
    
#     def search_candidates(self):
#         keyword = self.candidate_search.text().lower()
#         self.candidates_list.clear()
        
#         apps = self.db.get_applications_for_employer(self.employer_id)
        
#         for app in apps:
#             if (keyword in app.get('first_name', '').lower() or 
#                 keyword in app.get('last_name', '').lower() or 
#                 keyword in app.get('skills', '').lower()):
                
#                 # Get experience for display
#                 seeker_id = app.get('seeker_id')
#                 experience_years = 0
#                 if seeker_id:
#                     try:
#                         cursor = self.db.conn.cursor()
#                         cursor.execute("SELECT experience_years FROM job_seekers WHERE seeker_id = %s", (seeker_id,))
#                         seeker_data = cursor.fetchone()
#                         cursor.close()
#                         if seeker_data:
#                             experience_years = seeker_data.get('experience_years', 0)
#                     except:
#                         pass
                
#                 exp_display = f" | Exp: {experience_years} yrs" if experience_years > 0 else ""
#                 text = f"{app.get('first_name', '')} {app.get('last_name', '')}{exp_display}\n📧 {app.get('email', 'N/A')}\n🎯 Skills: {app.get('skills', 'N/A')}"
#                 self.candidates_list.addItem(text)
    
#     def open_messages(self):
#         try:
#             self.messages_win = MessagesWindow(self.db, self.user_id)
#             self.messages_win.show()
#         except Exception as err:
#             QMessageBox.warning(self, "Error", f"Failed to open messages: {str(err)}")
    
#     def logout(self):
#         self.close()
#         from login_window import LoginWindow
#         self.login = LoginWindow()
#         self.login.show()




from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS
from messages_window import MessagesWindow
from interview_window import InterviewWindow
import shutil
import os
import sys
import subprocess


class RecruiterDashboard(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.employer_id = self.db.get_employer_id(user_id)

        self.setWindowTitle("Recruiter Dashboard")
        self.setMinimumSize(1050, 720)
        self.resize(1200, 850)
        self.setStyleSheet(f"background-color:{COLORS['background']};")
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        self.center()
        self.setup_ui()
        self.load_jobs()
        self.load_applications()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-1200)//2, (sg.height()-850)//2, 1200, 850)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        ml = QVBoxLayout(central)
        ml.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border:none;background:transparent;")
        cw = QWidget()
        cl = QVBoxLayout(cw)
        cl.setSpacing(14)
        cl.setContentsMargins(20, 20, 20, 20)

        # Header
        hdr = QFrame()
        hdr.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:14px;")
        hdr.setFixedHeight(68)
        hl = QHBoxLayout(hdr)
        hl.setContentsMargins(16, 0, 16, 0)
        t = QLabel("🎯  RECRUITER DASHBOARD")
        t.setFont(QFont("Arial", 19, QFont.Bold))
        t.setStyleSheet(f"color:{COLORS['accent']};")
        hl.addWidget(t)
        hl.addStretch()
        
        for label, slot, bg in [
            ("💬 MESSAGES",    self.open_messages, COLORS['secondary']),
            ("📅 INTERVIEWS",  self.open_interviews, COLORS['info']),
            ("🚪 LOGOUT",      self.logout,         COLORS['error']),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(f"background-color:{bg};color:white;padding:8px 14px;border-radius:8px;font-weight:bold;font-size:12px;")
            b.clicked.connect(slot)
            hl.addWidget(b)
        cl.addWidget(hdr)

        # Stats
        sf = QFrame()
        sl = QHBoxLayout(sf)
        sl.setSpacing(16)
        self.jobs_card        = self._stat_card("💼 Posted Jobs",   "0")
        self.apps_card        = self._stat_card("📋 Applications",  "0")
        self.shortlisted_card = self._stat_card("⭐ Shortlisted",   "0")
        self.hired_card       = self._stat_card("✅ Hired",         "0")
        for c in [self.jobs_card, self.apps_card, self.shortlisted_card, self.hired_card]:
            sl.addWidget(c)
        cl.addWidget(sf)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{ background:{COLORS['background']};border:none; }}
            QTabBar::tab {{
                background:{COLORS['card']};color:{COLORS['primary']};
                padding:9px 22px;margin:4px;border-radius:8px;font-weight:bold;
            }}
            QTabBar::tab:selected {{ background:{COLORS['secondary']};color:white; }}
        """)

        # Post Job Tab
        pjt = QWidget()
        pjl = QVBoxLayout(pjt)
        pjl.setSpacing(10)
        pjl.setContentsMargins(16, 16, 16, 16)

        post_hdr = QLabel("📢  POST NEW JOB VACANCY")
        post_hdr.setFont(QFont("Arial", 14, QFont.Bold))
        post_hdr.setStyleSheet(f"color:{COLORS['primary']};")
        pjl.addWidget(post_hdr)

        fg = QGridLayout()
        fg.setSpacing(10)
        
        def _lbl(text):
            l = QLabel(text)
            l.setStyleSheet(f"color:{COLORS['text']};font-size:13px;font-weight:bold;")
            return l
            
        def _inp(ph):
            w = QLineEdit()
            w.setPlaceholderText(ph)
            w.setStyleSheet("padding:9px 12px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;")
            return w

        fg.addWidget(_lbl("Job Title:"),    0, 0)
        self.job_title = _inp("Job Title")
        fg.addWidget(self.job_title, 0, 1)
        
        fg.addWidget(_lbl("Location:"),     1, 0)
        self.job_location = _inp("City, Country")
        fg.addWidget(self.job_location, 1, 1)
        
        fg.addWidget(_lbl("Min Salary:"),   0, 2)
        self.salary_min = _inp("e.g. 50000")
        fg.addWidget(self.salary_min, 0, 3)
        
        fg.addWidget(_lbl("Max Salary:"),   1, 2)
        self.salary_max = _inp("e.g. 80000")
        fg.addWidget(self.salary_max, 1, 3)
        
        fg.addWidget(_lbl("Job Type:"),     2, 0)
        self.job_type = QComboBox()
        self.job_type.addItems(["Full-time", "Part-time", "Contract", "Freelance", "Remote", "Internship"])
        self.job_type.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        fg.addWidget(self.job_type, 2, 1)
        
        fg.addWidget(_lbl("Category:"),     2, 2)
        self.category = _inp("e.g. Engineering")
        fg.addWidget(self.category, 2, 3)
        
        fg.addWidget(_lbl("Skills Req.:"),  3, 0)
        self.skills_required = _inp("Python, SQL, React etc.")
        fg.addWidget(self.skills_required, 3, 1, 1, 3)
        
        self.is_featured = QCheckBox("⭐ Featured Job (Paid Listing – More Visibility)")
        self.is_featured.setStyleSheet(f"color:{COLORS['text']};font-size:13px;")
        fg.addWidget(self.is_featured, 4, 0, 1, 4)
        pjl.addLayout(fg)

        pjl.addWidget(_lbl("Job Description:"))
        self.job_desc = QTextEdit()
        self.job_desc.setPlaceholderText("Job Description")
        self.job_desc.setMaximumHeight(90)
        self.job_desc.setStyleSheet("padding:9px;border-radius:8px;border:1.5px solid #14213D;")
        pjl.addWidget(self.job_desc)

        pjl.addWidget(_lbl("Requirements:"))
        self.job_req = QTextEdit()
        self.job_req.setPlaceholderText("Requirements")
        self.job_req.setMaximumHeight(90)
        self.job_req.setStyleSheet("padding:9px;border-radius:8px;border:1.5px solid #14213D;")
        pjl.addWidget(self.job_req)

        post_btn = QPushButton("📤  POST JOB")
        post_btn.setFixedHeight(46)
        post_btn.setCursor(Qt.PointingHandCursor)
        post_btn.setFont(QFont("Arial", 13, QFont.Bold))
        post_btn.setStyleSheet(f"background-color:{COLORS['accent']};color:{COLORS['primary']};border-radius:10px;")
        post_btn.clicked.connect(self.post_job)
        pjl.addWidget(post_btn)
        self.tabs.addTab(pjt, "📢 POST JOB")

        # My Jobs Tab
        mjt = QWidget()
        mjl = QVBoxLayout(mjt)
        self.jobs_list = self._list_widget()
        mjl.addWidget(self.jobs_list)
        
        jbl = QHBoxLayout()
        for label, slot, bg, fg2 in [
            ("✏️ EDIT JOB",     self.edit_job,    COLORS['secondary'], "white"),
            ("🔁 CLOSE/REOPEN",  self.close_job,   COLORS['error'],     "white"),
            ("🔄 REFRESH",       self.load_jobs,   COLORS['info'],      "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(f"background-color:{bg};color:{fg2};padding:10px;border-radius:8px;font-weight:bold;")
            b.clicked.connect(slot)
            jbl.addWidget(b)
        mjl.addLayout(jbl)
        self.tabs.addTab(mjt, "💼 MY JOBS")

        # Applications Tab
        apt = QWidget()
        apl = QVBoxLayout(apt)
        apl.setSpacing(10)

        # Job Filter
        job_filter_frame = QFrame()
        job_filter_frame.setStyleSheet(f"background-color:{COLORS['card']};border-radius:10px;padding:8px;")
        job_filter_layout = QHBoxLayout(job_filter_frame)
        job_filter_layout.addWidget(QLabel("📂 Filter by Job:"))
        self.job_filter_combo = QComboBox()
        self.job_filter_combo.addItem("-- All Jobs --", None)
        self.job_filter_combo.setStyleSheet("padding:7px;border-radius:7px;border:1px solid #14213D;min-width:200px;")
        self.job_filter_combo.currentIndexChanged.connect(self.filter_applications_by_job)
        job_filter_layout.addWidget(self.job_filter_combo)
        job_filter_layout.addStretch()
        apl.addWidget(job_filter_frame)

        # Skill Filter
        filter_row = QHBoxLayout()
        self.skill_filter = QLineEdit()
        self.skill_filter.setPlaceholderText("🔍 Filter by Skill / Name / Experience / Certification")
        self.skill_filter.setStyleSheet("padding:9px 12px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;")
        filter_row.addWidget(self.skill_filter)
        
        af_btn = QPushButton("Apply Filter")
        af_btn.setStyleSheet(f"background-color:{COLORS['secondary']};color:white;padding:9px 18px;border-radius:8px;font-weight:bold;")
        af_btn.clicked.connect(self.filter_applications)
        filter_row.addWidget(af_btn)
        
        cl_btn = QPushButton("Clear")
        cl_btn.setStyleSheet(f"background-color:{COLORS['error']};color:white;padding:9px 14px;border-radius:8px;font-weight:bold;")
        cl_btn.clicked.connect(self.clear_filter)
        filter_row.addWidget(cl_btn)
        apl.addLayout(filter_row)

        self.apps_list = self._list_widget()
        apl.addWidget(self.apps_list)

        app_btns = QHBoxLayout()
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"])
        self.status_combo.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        app_btns.addWidget(QLabel("Update Status:"))
        app_btns.addWidget(self.status_combo)
        
        for label, slot, bg, fg3 in [
            ("✅ UPDATE STATUS",     self.update_status,       COLORS['accent'],    COLORS['primary']),
            ("📅 SCHEDULE INTERVIEW", self.schedule_interview, COLORS['success'],  "white"),
            ("📄 DOWNLOAD RESUME",   self.download_resume,     COLORS['secondary'], "white"),
        ]:
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(f"background-color:{bg};color:{fg3};padding:10px;border-radius:8px;font-weight:bold;")
            b.clicked.connect(slot)
            app_btns.addWidget(b)
        apl.addLayout(app_btns)
        self.tabs.addTab(apt, "📋 APPLICATIONS")

        # Candidate Search Tab
        cst = QWidget()
        csl = QVBoxLayout(cst)
        csl.setSpacing(10)
        
        cs_row = QHBoxLayout()
        self.candidate_search = QLineEdit()
        self.candidate_search.setPlaceholderText("🔍 Search candidates by name, skills, email, job title...")
        self.candidate_search.setStyleSheet("padding:9px 12px;border-radius:8px;border:1.5px solid #14213D;")
        cs_row.addWidget(self.candidate_search)
        
        cs_btn = QPushButton("🔍 SEARCH")
        cs_btn.setStyleSheet(f"background-color:{COLORS['secondary']};color:white;padding:9px 18px;border-radius:8px;font-weight:bold;")
        cs_btn.clicked.connect(self.search_candidates)
        cs_row.addWidget(cs_btn)
        csl.addLayout(cs_row)
        
        self.candidates_list = self._list_widget()
        csl.addWidget(self.candidates_list)
        self.tabs.addTab(cst, "👥 CANDIDATES")

        cl.addWidget(self.tabs)
        cl.addStretch()
        scroll.setWidget(cw)
        ml.addWidget(scroll)
        
        # Load job filter
        self.load_job_filter()

    def load_job_filter(self):
        self.job_filter_combo.clear()
        self.job_filter_combo.addItem("-- All Jobs --", None)
        jobs = self.db.get_jobs_by_employer(self.employer_id)
        for job in jobs:
            self.job_filter_combo.addItem(f"{job['title']} ({job.get('location', '')})", job['job_id'])

    def filter_applications_by_job(self):
        selected_job_id = self.job_filter_combo.currentData()
        self.apps_list.clear()
        
        apps = self.db.get_applications_for_employer(self.employer_id)
        if selected_job_id:
            apps = [app for app in apps if app.get('job_id') == selected_job_id]
        
        if not apps:
            self.apps_list.addItem("No applications for this job.")
            return
            
        for app in apps:
            self._add_app_item(app)

    def load_jobs(self):
        self.jobs_list.clear()
        if not self.employer_id:
            self.jobs_list.addItem("No employer profile linked. Contact admin.")
            return
        jobs = self.db.get_jobs_by_employer(self.employer_id)
        self.jobs_card.layout().itemAt(0).widget().setText(str(len(jobs)))
        for job in jobs:
            star = "⭐ " if job.get('is_featured') else ""
            status = "✅ Active" if job.get('is_active') else "🔴 Closed"
            text = f"{star}{job['title']}  –  {job.get('location', '')}\n{status}  |  📋 {job.get('total_applications', 0)} applications"
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, job)
            self.jobs_list.addItem(item)
        self.load_job_filter()

    def load_applications(self):
        self.apps_list.clear()
        if not self.employer_id:
            return
        apps = self.db.get_applications_for_employer(self.employer_id)
        total = len(apps)
        shortlisted = sum(1 for a in apps if a.get('app_status') == 'Shortlisted')
        hired = sum(1 for a in apps if a.get('app_status') == 'Hired')
        self.apps_card.layout().itemAt(0).widget().setText(str(total))
        self.shortlisted_card.layout().itemAt(0).widget().setText(str(shortlisted))
        self.hired_card.layout().itemAt(0).widget().setText(str(hired))
        for app in apps:
            self._add_app_item(app)

    def _get_seeker_extra(self, seeker_id):
        try:
            cursor = self.db.conn.cursor()
            cursor.execute("SELECT experience_years, certifications FROM job_seekers WHERE seeker_id=%s", (seeker_id,))
            row = cursor.fetchone()
            cursor.close()
            if row:
                return row.get('experience_years', 0), row.get('certifications', '') or ''
        except:
            pass
        return 0, ''

    def _add_app_item(self, app):
        status = app.get('app_status', 'Applied')
        skills = (app.get('skills') or 'Not listed')[:50]
        exp, cert = self._get_seeker_extra(app.get('seeker_id'))
        exp_txt = f" | Exp: {exp} yrs" if exp else ""
        cert_txt = f" | Cert: {cert[:30]}" if cert else ""
        text = (f"{app.get('title', '')}\n"
                f"👤 {app.get('first_name', '')} {app.get('last_name', '')}{exp_txt}{cert_txt}\n"
                f"📊 {status} | 🎯 Skills: {skills}")
        item = QListWidgetItem(text)
        item.setData(Qt.UserRole, app)
        self.apps_list.addItem(item)

    def filter_applications(self):
        term = self.skill_filter.text().strip().lower()
        selected_job_id = self.job_filter_combo.currentData()
        if not term and not selected_job_id:
            self.load_applications()
            return
        self.apps_list.clear()
        apps = self.db.get_applications_for_employer(self.employer_id)
        if selected_job_id:
            apps = [app for app in apps if app.get('job_id') == selected_job_id]
        count = 0
        for app in apps:
            exp, cert = self._get_seeker_extra(app.get('seeker_id'))
            fields = [
                app.get('skills', ''), app.get('first_name', ''), app.get('last_name', ''),
                app.get('title', ''), app.get('email', ''), cert,
                str(int(exp)), f"{exp} year", f"{exp} years"
            ]
            if not term or any(term in str(f).lower() for f in fields):
                self._add_app_item(app)
                count += 1
        if count == 0 and term:
            self.apps_list.addItem(f"No applications matched '{term}'.")
        elif count == 0 and selected_job_id:
            self.apps_list.addItem("No applications for this job.")

    def clear_filter(self):
        self.skill_filter.clear()
        self.job_filter_combo.setCurrentIndex(0)
        self.load_applications()

    def update_status(self):
        item = self.apps_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Select an application first.")
            return
        app = item.data(Qt.UserRole)
        status = self.status_combo.currentText()
        if self.db.update_application_status(app['application_id'], status):
            QMessageBox.information(self, "✅ Updated", f"Status set to: {status}")
            self.load_applications()
        else:
            QMessageBox.warning(self, "Error", "Failed to update status.")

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

        hf = QFrame()
        hf.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:10px;padding:10px;")
        hfl = QVBoxLayout(hf)
        hfl.addWidget(QLabel(f"👤 Candidate: {app.get('first_name', '')} {app.get('last_name', '')}"))
        hfl.addWidget(QLabel(f"💼 Job: {app.get('title', '')}"))
        lay.addWidget(hf)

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

        lay.addWidget(QLabel("⏱️ Duration:"))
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
        link.setPlaceholderText("Meeting link (for online)")
        link.setStyleSheet("padding:8px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(link)

        addr = QLineEdit()
        addr.setPlaceholderText("Address (for in-person)")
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
                QMessageBox.warning(dialog, "Error", "Failed to schedule.")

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

    def download_resume(self):
        import sys
        import subprocess
        import os
        
        item = self.apps_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Select an application first.")
            return
        app = item.data(Qt.UserRole)
        result = self.db.download_resume(app['application_id'], self.employer_id)
        if result and result.get('resume_path'):
            rp = result['resume_path']
            if os.path.exists(rp):
                if sys.platform == 'win32':
                    os.startfile(rp)
                elif sys.platform == 'darwin':
                    subprocess.call(['open', rp])
                else:
                    subprocess.call(['xdg-open', rp])
            else:
                QMessageBox.warning(self, "Not Found", f"Resume file not found:\n{rp}")
        else:
            QMessageBox.warning(self, "No Resume", "Candidate has not uploaded a resume.")

    def search_candidates(self):
        kw = self.candidate_search.text().strip().lower()
        self.candidates_list.clear()
        apps = self.db.get_applications_for_employer(self.employer_id)
        count = 0
        for app in apps:
            exp, _ = self._get_seeker_extra(app.get('seeker_id'))
            fields = [
                app.get('first_name', ''), app.get('last_name', ''),
                app.get('skills', ''), app.get('email', ''), app.get('title', ''),
                str(int(exp)), f"{exp} years"
            ]
            if not kw or any(kw in str(f).lower() for f in fields):
                exp_txt = f" | Exp: {exp} yrs" if exp else ""
                text = (f"{app.get('first_name', '')} {app.get('last_name', '')}{exp_txt}\n"
                       f"📧 {app.get('email', 'N/A')}  |  💼 {app.get('title', '')}\n"
                       f"🎯 Skills: {(app.get('skills') or 'N/A')[:60]}")
                self.candidates_list.addItem(text)
                count += 1
        if count == 0:
            self.candidates_list.addItem(f"No candidates found for '{kw}'.")

    def edit_job(self):
        item = self.jobs_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Select a job first.")
            return
        job = item.data(Qt.UserRole)
        dialog = QDialog(self)
        dialog.setWindowTitle("Edit Job")
        dialog.setMinimumSize(480, 440)
        dialog.setStyleSheet(f"background-color:{COLORS['background']};")
        lay = QVBoxLayout(dialog)
        lay.setSpacing(10)
        lay.setContentsMargins(22, 22, 22, 22)
        
        def _ed(val):
            w = QLineEdit(str(val or ''))
            w.setStyleSheet("padding:9px;border-radius:8px;border:1.5px solid #14213D;")
            return w
            
        lay.addWidget(QLabel("Job Title:"))
        t_in = _ed(job.get('title'))
        lay.addWidget(t_in)
        
        lay.addWidget(QLabel("Location:"))
        l_in = _ed(job.get('location'))
        lay.addWidget(l_in)
        
        lay.addWidget(QLabel("Description:"))
        d_in = QTextEdit(job.get('description', '') or '')
        d_in.setMaximumHeight(80)
        d_in.setStyleSheet("padding:9px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(d_in)
        
        lay.addWidget(QLabel("Requirements:"))
        r_in = QTextEdit(job.get('requirements', '') or '')
        r_in.setMaximumHeight(80)
        r_in.setStyleSheet("padding:9px;border-radius:8px;border:1.5px solid #14213D;")
        lay.addWidget(r_in)
        
        brow = QHBoxLayout()
        
        def _save():
            if not t_in.text().strip():
                QMessageBox.warning(dialog, "Error", "Title is required.")
                return
            if self.db.update_job(job['job_id'], t_in.text(), d_in.toPlainText(), r_in.toPlainText(), l_in.text()):
                QMessageBox.information(dialog, "✅ Saved", "Job updated.")
                dialog.accept()
                self.load_jobs()
            else:
                QMessageBox.warning(dialog, "Error", "Failed to update.")
                
        sb = QPushButton("💾 SAVE")
        sb.setStyleSheet(f"background-color:{COLORS['success']};color:white;padding:10px;border-radius:8px;font-weight:bold;")
        sb.clicked.connect(_save)
        brow.addWidget(sb)
        
        xb = QPushButton("❌ CANCEL")
        xb.setStyleSheet(f"background-color:{COLORS['error']};color:white;padding:10px;border-radius:8px;")
        xb.clicked.connect(dialog.reject)
        brow.addWidget(xb)
        
        lay.addLayout(brow)
        dialog.exec_()

    def close_job(self):
        item = self.jobs_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Select a job first.")
            return
        job = item.data(Qt.UserRole)
        action = "reopen" if not job.get('is_active') else "close"
        reply = QMessageBox.question(self, "Confirm", f"Are you sure you want to {action} this job?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            ok = self.db.reopen_job(job['job_id']) if not job.get('is_active') else self.db.close_job(job['job_id'])
            if ok:
                QMessageBox.information(self, "✅ Done", f"Job {action}d.")
                self.load_jobs()
            else:
                QMessageBox.warning(self, "Error", f"Failed to {action} job.")

    def open_messages(self):
        try:
            self.msg_win = MessagesWindow(self.db, self.user_id)
            self.msg_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def open_interviews(self):
        try:
            self.iv_win = InterviewWindow(self.db, self.user_id, 'employer')
            self.iv_win.show()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def logout(self):
        self.close()
        from login_window import LoginWindow
        self.login_win = LoginWindow()
        self.login_win.show()

    def post_job(self):
        title = self.job_title.text().strip()
        loc = self.job_location.text().strip()
        desc = self.job_desc.toPlainText().strip()
        req = self.job_req.toPlainText().strip()
        if not title or not loc or not desc or not req:
            QMessageBox.warning(self, "Validation", "Title, Location, Description and Requirements are required.")
            return
        try:
            s_min = int(self.salary_min.text()) if self.salary_min.text().strip() else None
            s_max = int(self.salary_max.text()) if self.salary_max.text().strip() else None
        except ValueError:
            QMessageBox.warning(self, "Error", "Salary must be numeric.")
            return
        jid = self.db.post_job(
            self.employer_id, title, desc, req, loc,
            s_min, s_max, self.job_type.currentText(),
            1 if self.is_featured.isChecked() else 0,
            "", "", self.category.text(), self.skills_required.text()
        )
        if jid:
            QMessageBox.information(self, "✅ Posted", "Job posted successfully!")
            for w in [self.job_title, self.job_location, self.salary_min, self.salary_max,
                      self.category, self.skills_required]:
                w.clear()
            self.job_desc.clear()
            self.job_req.clear()
            self.is_featured.setChecked(False)
            self.load_jobs()
            self.tabs.setCurrentIndex(1)
        else:
            QMessageBox.warning(self, "Error", "Failed to post job.")

    @staticmethod
    def _stat_card(label, value):
        card = QFrame()
        card.setMinimumWidth(130)
        card.setStyleSheet("QFrame{background-color:white;border-radius:12px;}")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(14, 10, 14, 10)
        vl = QLabel(value)
        vl.setFont(QFont("Arial", 22, QFont.Bold))
        vl.setStyleSheet(f"color:{COLORS['accent']};")
        vl.setAlignment(Qt.AlignCenter)
        lay.addWidget(vl)
        nl = QLabel(label)
        nl.setStyleSheet(f"color:{COLORS['primary']};font-size:11px;")
        nl.setAlignment(Qt.AlignCenter)
        nl.setWordWrap(True)
        lay.addWidget(nl)
        return card

    @staticmethod
    def _list_widget():
        lw = QListWidget()
        lw.setStyleSheet(f"""
            QListWidget {{
                background-color:{COLORS['card']};border-radius:10px;padding:8px;
            }}
            QListWidget::item {{
                background-color:white;margin:4px;padding:10px;
                border-radius:8px;border-left:4px solid {COLORS['accent']};
            }}
            QListWidget::item:selected {{
                background-color:{COLORS['accent']};color:{COLORS['primary']};
            }}
        """)
        return lw