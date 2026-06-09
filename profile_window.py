
# from PyQt5.QtWidgets import *
# from PyQt5.QtCore import *
# from PyQt5.QtGui import *
# from db_config import COLORS
# import os
# import shutil
# from datetime import datetime

# # ============================================
# # JOB SEEKER PROFILE WINDOW
# # ============================================
# class ProfileWindow(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.resume_path = ""
#         self.setWindowTitle("My Profile")
#         self.setMinimumSize(600, 700)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.user = self.db.get_user_by_id(user_id)
#         self.seeker = self.db.get_seeker_profile(user_id)
        
#         self.center()
#         self.setup_ui()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 600) // 2
#         y = (screen.height() - 700) // 2
#         self.setGeometry(x, y, 600, 700)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none; background: transparent;")
        
#         content = QWidget()
#         layout = QVBoxLayout(content)
#         layout.setSpacing(15)
#         layout.setContentsMargins(40, 30, 40, 30)
        
#         title = QLabel("👤 MY PROFILE")
#         title.setFont(QFont("Arial", 24, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['primary']};")
#         title.setAlignment(Qt.AlignCenter)
#         layout.addWidget(title)
        
#         if not self.seeker:
#             self.setup_profile_form(layout)
#         else:
#             self.setup_profile_view(layout)
        
#         scroll.setWidget(content)
#         main_layout = QVBoxLayout(central)
#         main_layout.addWidget(scroll)
    
#     def setup_profile_form(self, layout):
#         """Form for new users to complete their profile"""
#         info_label = QLabel("Please complete your profile")
#         info_label.setFont(QFont("Arial", 14))
#         info_label.setStyleSheet(f"color: {COLORS['secondary']};")
#         info_label.setAlignment(Qt.AlignCenter)
#         layout.addWidget(info_label)
        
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
        
#         # Personal Information
#         personal_title = QLabel("📋 PERSONAL INFORMATION")
#         personal_title.setFont(QFont("Arial", 14, QFont.Bold))
#         personal_title.setStyleSheet(f"color: {COLORS['primary']};")
#         card_layout.addWidget(personal_title)
        
#         self.first_name_input = QLineEdit()
#         self.first_name_input.setPlaceholderText("First Name *")
#         self.first_name_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.first_name_input)
        
#         self.last_name_input = QLineEdit()
#         self.last_name_input.setPlaceholderText("Last Name *")
#         self.last_name_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.last_name_input)
        
#         self.phone_input = QLineEdit()
#         self.phone_input.setPlaceholderText("Phone Number")
#         self.phone_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.phone_input)
        
#         self.city_input = QLineEdit()
#         self.city_input.setPlaceholderText("City")
#         self.city_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.city_input)
        
#         # Professional Information
#         prof_title = QLabel("💼 PROFESSIONAL INFORMATION")
#         prof_title.setFont(QFont("Arial", 14, QFont.Bold))
#         prof_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
#         card_layout.addWidget(prof_title)
        
#         self.skills_input = QLineEdit()
#         self.skills_input.setPlaceholderText("Skills (comma separated) *")
#         self.skills_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.skills_input)
        
#         card_layout.addWidget(QLabel("Experience (years):"))
#         self.exp_input = QComboBox()
#         self.exp_input.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
#         self.exp_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.exp_input)
        
#         card_layout.addWidget(QLabel("Education:"))
#         self.education_input = QTextEdit()
#         self.education_input.setPlaceholderText("Education (Degree, Institution, Year)")
#         self.education_input.setMaximumHeight(80)
#         self.education_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.education_input)
        
#         card_layout.addWidget(QLabel("Certifications:"))
#         self.certifications_input = QTextEdit()
#         self.certifications_input.setPlaceholderText("Certifications (e.g., AWS Certified, PMP)")
#         self.certifications_input.setMaximumHeight(80)
#         self.certifications_input.setStyleSheet("padding: 10px; border-radius: 8px; border: 1px solid #14213D;")
#         card_layout.addWidget(self.certifications_input)
        
#         # Resume Upload
#         resume_label = QLabel("📄 RESUME/CV UPLOAD")
#         resume_label.setFont(QFont("Arial", 12, QFont.Bold))
#         resume_label.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
#         card_layout.addWidget(resume_label)
        
#         resume_upload_layout = QHBoxLayout()
#         self.resume_file_label = QLabel("No file selected")
#         self.resume_file_label.setStyleSheet(f"color: {COLORS['text']};")
#         resume_upload_layout.addWidget(self.resume_file_label)
        
#         browse_btn = QPushButton("Browse")
#         browse_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#                 padding: 5px 15px;
#                 border-radius: 5px;
#             }}
#         """)
#         browse_btn.clicked.connect(self.browse_resume)
#         resume_upload_layout.addWidget(browse_btn)
#         card_layout.addLayout(resume_upload_layout)
        
#         save_btn = QPushButton("SAVE PROFILE")
#         save_btn.setFont(QFont("Arial", 14, QFont.Bold))
#         save_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#                 padding: 12px;
#                 border-radius: 8px;
#                 margin-top: 10px;
#             }}
#             QPushButton:hover {{
#                 background-color: {COLORS['secondary']};
#                 color: white;
#             }}
#         """)
#         save_btn.clicked.connect(self.save_profile)
#         card_layout.addWidget(save_btn)
        
#         close_btn = QPushButton("CLOSE")
#         close_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 10px;
#                 border-radius: 8px;
#             }}
#         """)
#         close_btn.clicked.connect(self.close)
#         card_layout.addWidget(close_btn)
        
#         layout.addWidget(card)
    
#     def setup_profile_view(self, layout):
#         """View existing profile"""
#         # Personal Information Card
#         personal_card = QFrame()
#         personal_card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 20px;
#             }}
#         """)
#         personal_layout = QVBoxLayout(personal_card)
        
#         personal_title = QLabel("📋 PERSONAL INFORMATION")
#         personal_title.setFont(QFont("Arial", 14, QFont.Bold))
#         personal_title.setStyleSheet(f"color: {COLORS['primary']};")
#         personal_layout.addWidget(personal_title)
        
#         info = [
#             ("Full Name", f"{self.seeker.get('first_name', '')} {self.seeker.get('last_name', '')}"),
#             ("Email", self.user['email'] if self.user else "N/A"),
#             ("Phone", self.seeker.get('phone') or "Not set"),
#             ("City", self.seeker.get('city') or "Not set"),
#         ]
        
#         for label, value in info:
#             frame = QFrame()
#             frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#             frame_layout = QHBoxLayout(frame)
            
#             label_widget = QLabel(f"<b>{label}:</b>")
#             label_widget.setStyleSheet(f"color: {COLORS['primary']};")
#             label_widget.setFixedWidth(100)
#             value_widget = QLabel(str(value))
#             value_widget.setStyleSheet(f"color: {COLORS['text']};")
            
#             frame_layout.addWidget(label_widget)
#             frame_layout.addWidget(value_widget)
#             frame_layout.addStretch()
#             personal_layout.addWidget(frame)
        
#         layout.addWidget(personal_card)
        
#         # Professional Information Card
#         prof_card = QFrame()
#         prof_card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 20px;
#             }}
#         """)
#         prof_layout = QVBoxLayout(prof_card)
        
#         prof_title = QLabel("💼 PROFESSIONAL INFORMATION")
#         prof_title.setFont(QFont("Arial", 14, QFont.Bold))
#         prof_title.setStyleSheet(f"color: {COLORS['primary']};")
#         prof_layout.addWidget(prof_title)
        
#         # Skills
#         skills_frame = QFrame()
#         skills_frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#         skills_layout = QVBoxLayout(skills_frame)
#         skills_label = QLabel("<b>Skills:</b>")
#         skills_label.setStyleSheet(f"color: {COLORS['primary']};")
#         skills_value = QLabel(self.seeker.get('skills') or "Not set")
#         skills_value.setStyleSheet(f"color: {COLORS['text']};")
#         skills_value.setWordWrap(True)
#         skills_layout.addWidget(skills_label)
#         skills_layout.addWidget(skills_value)
#         prof_layout.addWidget(skills_frame)
        
#         # Experience
#         exp_frame = QFrame()
#         exp_frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#         exp_layout = QHBoxLayout(exp_frame)
#         exp_label = QLabel("<b>Experience:</b>")
#         exp_label.setStyleSheet(f"color: {COLORS['primary']};")
#         exp_label.setFixedWidth(100)
#         exp_value = QLabel(f"{self.seeker.get('experience_years', 0)} years")
#         exp_value.setStyleSheet(f"color: {COLORS['text']};")
#         exp_layout.addWidget(exp_label)
#         exp_layout.addWidget(exp_value)
#         exp_layout.addStretch()
#         prof_layout.addWidget(exp_frame)
        
#         # Education
#         edu_frame = QFrame()
#         edu_frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#         edu_layout = QVBoxLayout(edu_frame)
#         edu_label = QLabel("<b>Education:</b>")
#         edu_label.setStyleSheet(f"color: {COLORS['primary']};")
#         edu_value = QLabel(self.seeker.get('education') or "Not set")
#         edu_value.setStyleSheet(f"color: {COLORS['text']};")
#         edu_value.setWordWrap(True)
#         edu_layout.addWidget(edu_label)
#         edu_layout.addWidget(edu_value)
#         prof_layout.addWidget(edu_frame)
        
#         # Certifications
#         cert_frame = QFrame()
#         cert_frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#         cert_layout = QVBoxLayout(cert_frame)
#         cert_label = QLabel("<b>Certifications:</b>")
#         cert_label.setStyleSheet(f"color: {COLORS['primary']};")
#         cert_value = QLabel(self.seeker.get('certifications') or "Not set")
#         cert_value.setStyleSheet(f"color: {COLORS['text']};")
#         cert_value.setWordWrap(True)
#         cert_layout.addWidget(cert_label)
#         cert_layout.addWidget(cert_value)
#         prof_layout.addWidget(cert_frame)
        
#         layout.addWidget(prof_card)
        
#         # Resume Card
#         resume_card = QFrame()
#         resume_card.setStyleSheet(f"""
#             QFrame {{
#                 background-color: {COLORS['card']};
#                 border-radius: 15px;
#                 padding: 20px;
#             }}
#         """)
#         resume_layout = QVBoxLayout(resume_card)
        
#         resume_title = QLabel("📄 RESUME/CV")
#         resume_title.setFont(QFont("Arial", 14, QFont.Bold))
#         resume_title.setStyleSheet(f"color: {COLORS['primary']};")
#         resume_layout.addWidget(resume_title)
        
#         resume_path = self.seeker.get('resume_path')
#         if resume_path and os.path.exists(resume_path):
#             status_label = QLabel("✅ Status: Uploaded")
#             status_label.setStyleSheet(f"color: {COLORS['success']};")
#             resume_layout.addWidget(status_label)
            
#             view_btn = QPushButton("📄 View Resume")
#             view_btn.setStyleSheet(f"""
#                 QPushButton {{
#                     background-color: {COLORS['secondary']};
#                     color: white;
#                     padding: 8px;
#                     border-radius: 8px;
#                 }}
#             """)
#             view_btn.clicked.connect(self.view_resume)
#             resume_layout.addWidget(view_btn)
#         else:
#             status_label = QLabel("❌ Status: Not Uploaded")
#             status_label.setStyleSheet(f"color: {COLORS['error']};")
#             resume_layout.addWidget(status_label)
        
#         upload_btn = QPushButton("📤 Upload Resume")
#         upload_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['primary']};
#                 color: white;
#                 padding: 8px;
#                 border-radius: 8px;
#             }}
#         """)
#         upload_btn.clicked.connect(self.upload_resume)
#         resume_layout.addWidget(upload_btn)
        
#         layout.addWidget(resume_card)
        
#         # Edit Profile Button
#         edit_btn = QPushButton("✏️ EDIT PROFILE")
#         edit_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['accent']};
#                 color: {COLORS['primary']};
#                 padding: 10px;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 margin-top: 10px;
#             }}
#         """)
#         edit_btn.clicked.connect(self.edit_profile)
#         layout.addWidget(edit_btn)
        
#         close_btn = QPushButton("CLOSE")
#         close_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 10px;
#                 border-radius: 8px;
#             }}
#         """)
#         close_btn.clicked.connect(self.close)
#         layout.addWidget(close_btn)
    
#     def browse_resume(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self, "Select Resume/CV", "", "PDF Files (*.pdf);;Word Files (*.docx);;All Files (*)"
#         )
#         if file_path:
#             self.resume_path = file_path
#             self.resume_file_label.setText(os.path.basename(file_path))
    
#     def save_profile(self):
#         first_name = self.first_name_input.text().strip()
#         last_name = self.last_name_input.text().strip()
#         skills = self.skills_input.text().strip()
        
#         if not first_name or not last_name or not skills:
#             QMessageBox.warning(self, "Error", "Please fill all required fields (*)")
#             return
        
#         exp_value = self.exp_input.currentText()
#         exp_years = float(exp_value) if exp_value != "10+" else 10
        
#         saved_resume_path = ""
#         if hasattr(self, 'resume_path') and self.resume_path:
#             resume_dir = "uploads/resumes"
#             if not os.path.exists(resume_dir):
#                 os.makedirs(resume_dir)
#             filename = f"resume_{self.user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{os.path.splitext(self.resume_path)[1]}"
#             saved_resume_path = os.path.join(resume_dir, filename)
#             shutil.copy2(self.resume_path, saved_resume_path)
        
#         success = self.db.create_seeker_profile(
#             self.user_id, first_name, last_name,
#             self.phone_input.text(), self.city_input.text(),
#             skills, exp_years,
#             self.education_input.toPlainText(),
#             self.certifications_input.toPlainText(),
#             saved_resume_path, "", "", ""
#         )
        
#         if success:
#             QMessageBox.information(self, "Success", "Profile saved successfully!")
#             self.close()
#         else:
#             QMessageBox.warning(self, "Error", "Failed to save profile")
    
#     def edit_profile(self):
#         dialog = QDialog(self)
#         dialog.setWindowTitle("Edit Profile")
#         dialog.setMinimumSize(500, 600)
#         dialog.setWindowModality(Qt.ApplicationModal)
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
        
#         form_layout.addWidget(QLabel("First Name:"))
#         first_name = QLineEdit(self.seeker.get('first_name', ''))
#         first_name.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(first_name)
        
#         form_layout.addWidget(QLabel("Last Name:"))
#         last_name = QLineEdit(self.seeker.get('last_name', ''))
#         last_name.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(last_name)
        
#         form_layout.addWidget(QLabel("Phone:"))
#         phone = QLineEdit(self.seeker.get('phone', ''))
#         phone.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(phone)
        
#         form_layout.addWidget(QLabel("City:"))
#         city = QLineEdit(self.seeker.get('city', ''))
#         city.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(city)
        
#         form_layout.addWidget(QLabel("Skills (comma separated):"))
#         skills = QLineEdit(self.seeker.get('skills', ''))
#         skills.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(skills)
        
#         form_layout.addWidget(QLabel("Experience (years):"))
#         exp_combo = QComboBox()
#         exp_combo.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
#         current_exp = int(self.seeker.get('experience_years', 0))
#         if current_exp <= 9:
#             exp_combo.setCurrentText(str(current_exp))
#         else:
#             exp_combo.setCurrentText("10+")
#         exp_combo.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(exp_combo)
        
#         form_layout.addWidget(QLabel("Education:"))
#         education = QTextEdit(self.seeker.get('education', ''))
#         education.setMaximumHeight(80)
#         education.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(education)
        
#         form_layout.addWidget(QLabel("Certifications:"))
#         certifications = QTextEdit(self.seeker.get('certifications', ''))
#         certifications.setMaximumHeight(80)
#         certifications.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
#         form_layout.addWidget(certifications)
        
#         scroll.setWidget(content)
#         layout.addWidget(scroll)
        
#         btn_layout = QHBoxLayout()
        
#         def save_changes():
#             exp_value = exp_combo.currentText()
#             exp_years = float(exp_value) if exp_value != "10+" else 10
            
#             success = self.db.update_seeker_profile(
#                 self.user_id,
#                 first_name.text(), last_name.text(),
#                 phone.text(), city.text(),
#                 skills.text(), exp_years,
#                 education.toPlainText(),
#                 certifications.toPlainText()
#             )
            
#             if success:
#                 QMessageBox.information(dialog, "Success", "Profile updated successfully!")
#                 dialog.accept()
#                 self.close()
#             else:
#                 QMessageBox.warning(dialog, "Error", "Failed to update profile")
        
#         save_btn = QPushButton("SAVE CHANGES")
#         save_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['success']};
#                 color: white;
#                 padding: 10px;
#                 border-radius: 8px;
#                 font-weight: bold;
#             }}
#         """)
#         save_btn.clicked.connect(save_changes)
#         btn_layout.addWidget(save_btn)
        
#         cancel_btn = QPushButton("CANCEL")
#         cancel_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 10px;
#                 border-radius: 8px;
#             }}
#         """)
#         cancel_btn.clicked.connect(dialog.reject)
#         btn_layout.addWidget(cancel_btn)
        
#         layout.addLayout(btn_layout)
        
#         dialog.exec_()
#         if dialog.result() == QDialog.Accepted:
#             self.close()
#             new_profile = ProfileWindow(self.db, self.user_id)
#             new_profile.show()
    
#     def upload_resume(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self, "Select Resume", "", "PDF Files (*.pdf);;Word Files (*.docx);;All Files (*)"
#         )
#         if file_path:
#             try:
#                 resume_dir = "uploads/resumes"
#                 if not os.path.exists(resume_dir):
#                     os.makedirs(resume_dir)
                
#                 file_extension = os.path.splitext(file_path)[1]
#                 filename = f"resume_{self.user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{file_extension}"
#                 saved_path = os.path.join(resume_dir, filename)
#                 shutil.copy2(file_path, saved_path)
                
#                 cursor = self.db.conn.cursor()
#                 cursor.execute("""
#                     UPDATE job_seekers 
#                     SET resume_path = %s
#                     WHERE user_id = %s
#                 """, (saved_path, self.user_id))
#                 self.db.conn.commit()
#                 cursor.close()
                
#                 QMessageBox.information(self, "Success", "Resume uploaded successfully!")
#                 self.close()
#                 new_profile = ProfileWindow(self.db, self.user_id)
#                 new_profile.show()
#             except Exception as e:
#                 print(f"Upload error: {e}")
#                 QMessageBox.warning(self, "Error", f"Failed to upload resume: {str(e)}")
    
#     def view_resume(self):
#         if self.seeker and self.seeker.get('resume_path') and os.path.exists(self.seeker['resume_path']):
#             os.startfile(self.seeker['resume_path'])
#         else:
#             QMessageBox.warning(self, "Error", "Resume file not found!")


# # ============================================
# # EMPLOYER PROFILE WINDOW
# # ============================================
# class EmployerProfileWindow(QMainWindow):
#     def __init__(self, db, user_id):
#         super().__init__()
#         self.db = db
#         self.user_id = user_id
#         self.setWindowTitle("Company Profile")
#         self.setMinimumSize(600, 600)
#         self.setStyleSheet(f"background-color: {COLORS['background']};")
        
#         self.employer = self.db.get_employer_profile(user_id)
#         self.user = self.db.get_user_by_id(user_id)
        
#         self.center()
#         self.setup_ui()
    
#     def center(self):
#         screen = QApplication.primaryScreen().geometry()
#         x = (screen.width() - 600) // 2
#         y = (screen.height() - 600) // 2
#         self.setGeometry(x, y, 600, 600)
    
#     def setup_ui(self):
#         central = QWidget()
#         self.setCentralWidget(central)
        
#         scroll = QScrollArea()
#         scroll.setWidgetResizable(True)
#         scroll.setStyleSheet("border: none; background: transparent;")
        
#         content = QWidget()
#         layout = QVBoxLayout(content)
#         layout.setSpacing(15)
#         layout.setContentsMargins(40, 30, 40, 30)
        
#         title = QLabel("🏢 COMPANY PROFILE")
#         title.setFont(QFont("Arial", 24, QFont.Bold))
#         title.setStyleSheet(f"color: {COLORS['primary']};")
#         title.setAlignment(Qt.AlignCenter)
#         layout.addWidget(title)
        
#         if not self.employer:
#             no_profile = QLabel("No company profile found.")
#             no_profile.setAlignment(Qt.AlignCenter)
#             layout.addWidget(no_profile)
#         else:
#             card = QFrame()
#             card.setStyleSheet(f"""
#                 QFrame {{
#                     background-color: {COLORS['card']};
#                     border-radius: 15px;
#                     padding: 20px;
#                 }}
#             """)
#             card_layout = QVBoxLayout(card)
            
#             info = [
#                 ("Company Name", self.employer.get('company_name', 'Not set')),
#                 ("Email", self.user['email'] if self.user else "N/A"),
#                 ("Industry", self.employer.get('industry', 'Not set')),
#                 ("Location", self.employer.get('location', 'Not set')),
#                 ("Contact Phone", self.employer.get('contact_phone', 'Not set')),
#                 ("Website", self.employer.get('website_url', 'Not set')),
#                 ("Company Size", self.employer.get('company_size', 'Not set')),
#                 ("Founded Year", str(self.employer.get('founded_year', 'Not set')) if self.employer.get('founded_year') else 'Not set'),
#                 ("Verified", "✓ Yes" if self.employer.get('is_verified') else "✗ No"),
#             ]
            
#             for label, value in info:
#                 frame = QFrame()
#                 frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#                 frame_layout = QHBoxLayout(frame)
                
#                 label_widget = QLabel(f"<b>{label}:</b>")
#                 label_widget.setStyleSheet(f"color: {COLORS['primary']};")
#                 label_widget.setFixedWidth(120)
#                 value_widget = QLabel(str(value))
#                 value_widget.setStyleSheet(f"color: {COLORS['text']};")
#                 value_widget.setWordWrap(True)
                
#                 frame_layout.addWidget(label_widget)
#                 frame_layout.addWidget(value_widget)
#                 frame_layout.addStretch()
#                 card_layout.addWidget(frame)
            
#             # Description
#             desc_frame = QFrame()
#             desc_frame.setStyleSheet(f"background-color: {COLORS['background']}; border-radius: 10px; padding: 8px; margin: 5px;")
#             desc_layout = QVBoxLayout(desc_frame)
#             desc_label = QLabel("<b>Description:</b>")
#             desc_label.setStyleSheet(f"color: {COLORS['primary']};")
#             desc_value = QLabel(self.employer.get('company_description', 'Not set'))
#             desc_value.setStyleSheet(f"color: {COLORS['text']};")
#             desc_value.setWordWrap(True)
#             desc_layout.addWidget(desc_label)
#             desc_layout.addWidget(desc_value)
#             card_layout.addWidget(desc_frame)
            
#             layout.addWidget(card)
        
#         close_btn = QPushButton("CLOSE")
#         close_btn.setStyleSheet(f"""
#             QPushButton {{
#                 background-color: {COLORS['error']};
#                 color: white;
#                 padding: 10px;
#                 border-radius: 8px;
#             }}
#         """)
#         close_btn.clicked.connect(self.close)
#         layout.addWidget(close_btn)
        
#         scroll.setWidget(content)
#         main_layout = QVBoxLayout(central)
#         main_layout.addWidget(scroll)



from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS
import os
import shutil
from datetime import datetime

# ============================================
# JOB SEEKER PROFILE WINDOW
# ============================================
class ProfileWindow(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.resume_path = ""
        self.setWindowTitle("My Profile")
        self.setMinimumSize(900, 700)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        self.user = self.db.get_user_by_id(user_id)
        self.seeker = self.db.get_seeker_profile(user_id)
        
        self.center()
        self.setup_ui()
    
    def center(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 900) // 2
        y = (screen.height() - 700) // 2
        self.setGeometry(x, y, 900, 700)
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setSpacing(15)
        layout.setContentsMargins(40, 30, 40, 30)
        
        title = QLabel("👤 MY PROFILE")
        title.setFont(QFont("Arial", 24, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        if not self.seeker:
            self.setup_profile_form(layout)
        else:
            self.setup_profile_view(layout)
        
        scroll.setWidget(content)
        main_layout = QVBoxLayout(central)
        main_layout.addWidget(scroll)
    
    def setup_profile_form(self, layout):
        """Form for new users to complete their profile"""
        info_label = QLabel("Please complete your profile")
        info_label.setFont(QFont("Arial", 14))
        info_label.setStyleSheet(f"color: {COLORS['secondary']};")
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)
        
        # Two column layout for form
        form_container = QWidget()
        form_grid = QGridLayout(form_container)
        form_grid.setSpacing(15)
        
        # Personal Information Section
        personal_title = QLabel("📋 PERSONAL INFORMATION")
        personal_title.setFont(QFont("Arial", 12, QFont.Bold))
        personal_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
        form_grid.addWidget(personal_title, 0, 0, 1, 2)
        
        # Row 1: First Name & Last Name
        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("First Name *")
        self.first_name_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("First Name:"), 1, 0)
        form_grid.addWidget(self.first_name_input, 1, 1)
        
        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Last Name *")
        self.last_name_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Last Name:"), 2, 0)
        form_grid.addWidget(self.last_name_input, 2, 1)
        
        # Row 2: Phone & City
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone Number")
        self.phone_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Phone:"), 3, 0)
        form_grid.addWidget(self.phone_input, 3, 1)
        
        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("City")
        self.city_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("City:"), 4, 0)
        form_grid.addWidget(self.city_input, 4, 1)
        
        # Professional Information Section
        prof_title = QLabel("💼 PROFESSIONAL INFORMATION")
        prof_title.setFont(QFont("Arial", 12, QFont.Bold))
        prof_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
        form_grid.addWidget(prof_title, 5, 0, 1, 2)
        
        # Row 3: Skills
        self.skills_input = QLineEdit()
        self.skills_input.setPlaceholderText("Skills (comma separated) *")
        self.skills_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Skills:"), 6, 0)
        form_grid.addWidget(self.skills_input, 6, 1)
        
        # Row 4: Experience & Education
        self.exp_input = QComboBox()
        self.exp_input.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
        self.exp_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Experience (years):"), 7, 0)
        form_grid.addWidget(self.exp_input, 7, 1)
        
        self.education_input = QTextEdit()
        self.education_input.setPlaceholderText("Education (Degree, Institution, Year)")
        self.education_input.setMaximumHeight(80)
        self.education_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Education:"), 8, 0)
        form_grid.addWidget(self.education_input, 8, 1)
        
        # Row 5: Certifications
        self.certifications_input = QTextEdit()
        self.certifications_input.setPlaceholderText("Certifications (e.g., AWS Certified, PMP)")
        self.certifications_input.setMaximumHeight(80)
        self.certifications_input.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_grid.addWidget(QLabel("Certifications:"), 9, 0)
        form_grid.addWidget(self.certifications_input, 9, 1)
        
        # Resume Upload Section
        resume_title = QLabel("📄 RESUME/CV UPLOAD")
        resume_title.setFont(QFont("Arial", 12, QFont.Bold))
        resume_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
        form_grid.addWidget(resume_title, 10, 0, 1, 2)
        
        self.resume_file_label = QLabel("No file selected")
        self.resume_file_label.setStyleSheet(f"color: {COLORS['text']};")
        form_grid.addWidget(self.resume_file_label, 11, 0)
        
        browse_btn = QPushButton("Browse")
        browse_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['secondary']};
                color: white;
                padding: 5px 15px;
                border-radius: 5px;
            }}
        """)
        browse_btn.clicked.connect(self.browse_resume)
        form_grid.addWidget(browse_btn, 11, 1)
        
        # Buttons
        btn_container = QWidget()
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setSpacing(10)
        
        save_btn = QPushButton("SAVE PROFILE")
        save_btn.setFont(QFont("Arial", 12, QFont.Bold))
        save_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
                padding: 10px;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        save_btn.clicked.connect(self.save_profile)
        btn_layout.addWidget(save_btn)
        
        close_btn = QPushButton("CLOSE")
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['error']};
                color: white;
                padding: 10px;
                border-radius: 6px;
            }}
        """)
        close_btn.clicked.connect(self.close)
        btn_layout.addWidget(close_btn)
        
        form_grid.addWidget(btn_container, 12, 0, 1, 2)
        
        form_container.setStyleSheet(f"""
            QWidget {{
                background-color: {COLORS['card']};
                border-radius: 10px;
                padding: 20px;
            }}
        """)
        layout.addWidget(form_container)
    
    def setup_profile_view(self, layout):
        """View existing profile - Compact Column Format"""
        
        # Create two column layout
        columns_container = QWidget()
        columns_layout = QHBoxLayout(columns_container)
        columns_layout.setSpacing(20)
        
        # Column 1 - Personal Information
        col1 = QFrame()
        col1.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 10px;
                padding: 15px;
            }}
        """)
        col1_layout = QVBoxLayout(col1)
        
        personal_title = QLabel("📋 PERSONAL INFORMATION")
        personal_title.setFont(QFont("Arial", 12, QFont.Bold))
        personal_title.setStyleSheet(f"color: {COLORS['primary']}; margin-bottom: 10px;")
        col1_layout.addWidget(personal_title)
        
        personal_info = [
            ("Full Name", f"{self.seeker.get('first_name', '')} {self.seeker.get('last_name', '')}"),
            ("Email", self.user['email'] if self.user else "N/A"),
            ("Phone", self.seeker.get('phone') or "Not set"),
            ("City", self.seeker.get('city') or "Not set"),
        ]
        
        for label, value in personal_info:
            info_widget = QLabel(f"<b>{label}:</b> {value}")
            info_widget.setStyleSheet(f"""
                color: {COLORS['text']};
                padding: 5px;
                background-color: {COLORS['background']};
                border-radius: 5px;
                margin: 2px;
            """)
            info_widget.setWordWrap(True)
            col1_layout.addWidget(info_widget)
        
        col1_layout.addStretch()
        columns_layout.addWidget(col1, 1)
        
        # Column 2 - Professional Information
        col2 = QFrame()
        col2.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 10px;
                padding: 15px;
            }}
        """)
        col2_layout = QVBoxLayout(col2)
        
        prof_title = QLabel("💼 PROFESSIONAL INFORMATION")
        prof_title.setFont(QFont("Arial", 12, QFont.Bold))
        prof_title.setStyleSheet(f"color: {COLORS['primary']}; margin-bottom: 10px;")
        col2_layout.addWidget(prof_title)
        
        # Skills
        skills_widget = QLabel(f"<b>Skills:</b><br>{self.seeker.get('skills') or 'Not set'}")
        skills_widget.setStyleSheet(f"""
            color: {COLORS['text']};
            padding: 5px;
            background-color: {COLORS['background']};
            border-radius: 5px;
            margin: 2px;
        """)
        skills_widget.setWordWrap(True)
        col2_layout.addWidget(skills_widget)
        
        # Experience
        exp_widget = QLabel(f"<b>Experience:</b> {self.seeker.get('experience_years', 0)} years")
        exp_widget.setStyleSheet(f"""
            color: {COLORS['text']};
            padding: 5px;
            background-color: {COLORS['background']};
            border-radius: 5px;
            margin: 2px;
        """)
        col2_layout.addWidget(exp_widget)
        
        # Education
        edu_widget = QLabel(f"<b>Education:</b><br>{self.seeker.get('education') or 'Not set'}")
        edu_widget.setStyleSheet(f"""
            color: {COLORS['text']};
            padding: 5px;
            background-color: {COLORS['background']};
            border-radius: 5px;
            margin: 2px;
        """)
        edu_widget.setWordWrap(True)
        col2_layout.addWidget(edu_widget)
        
        # Certifications
        cert_widget = QLabel(f"<b>Certifications:</b><br>{self.seeker.get('certifications') or 'Not set'}")
        cert_widget.setStyleSheet(f"""
            color: {COLORS['text']};
            padding: 5px;
            background-color: {COLORS['background']};
            border-radius: 5px;
            margin: 2px;
        """)
        cert_widget.setWordWrap(True)
        col2_layout.addWidget(cert_widget)
        
        col2_layout.addStretch()
        columns_layout.addWidget(col2, 1)
        
        layout.addWidget(columns_container)
        
        # Resume Card - Full Width
        resume_card = QFrame()
        resume_card.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 10px;
                padding: 15px;
                margin-top: 10px;
            }}
        """)
        resume_layout = QHBoxLayout(resume_card)
        
        resume_title = QLabel("📄 RESUME/CV")
        resume_title.setFont(QFont("Arial", 12, QFont.Bold))
        resume_title.setStyleSheet(f"color: {COLORS['primary']};")
        resume_layout.addWidget(resume_title)
        
        resume_path = self.seeker.get('resume_path')
        if resume_path and os.path.exists(resume_path):
            status_label = QLabel("✅ Uploaded")
            status_label.setStyleSheet(f"color: {COLORS['success']};")
            resume_layout.addWidget(status_label)
            
            view_btn = QPushButton("📄 View")
            view_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['secondary']};
                    color: white;
                    padding: 5px 15px;
                    border-radius: 5px;
                }}
            """)
            view_btn.clicked.connect(self.view_resume)
            resume_layout.addWidget(view_btn)
        else:
            status_label = QLabel("❌ Not Uploaded")
            status_label.setStyleSheet(f"color: {COLORS['error']};")
            resume_layout.addWidget(status_label)
        
        upload_btn = QPushButton("📤 Upload")
        upload_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                padding: 5px 15px;
                border-radius: 5px;
            }}
        """)
        upload_btn.clicked.connect(self.upload_resume)
        resume_layout.addWidget(upload_btn)
        
        resume_layout.addStretch()
        layout.addWidget(resume_card)
        
        # Buttons Row
        btn_container = QWidget()
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setSpacing(10)
        
        edit_btn = QPushButton("✏️ EDIT PROFILE")
        edit_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
                padding: 8px;
                border-radius: 6px;
                font-weight: bold;
            }}
        """)
        edit_btn.clicked.connect(self.edit_profile)
        btn_layout.addWidget(edit_btn)
        
        close_btn = QPushButton("CLOSE")
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['error']};
                color: white;
                padding: 8px;
                border-radius: 6px;
            }}
        """)
        close_btn.clicked.connect(self.close)
        btn_layout.addWidget(close_btn)
        
        layout.addWidget(btn_container)
    
    def browse_resume(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Resume/CV", "", "PDF Files (*.pdf);;Word Files (*.docx);;All Files (*)"
        )
        if file_path:
            self.resume_path = file_path
            self.resume_file_label.setText(os.path.basename(file_path))
    
    def save_profile(self):
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        skills = self.skills_input.text().strip()
        
        if not first_name or not last_name or not skills:
            QMessageBox.warning(self, "Error", "Please fill all required fields (*)")
            return
        
        exp_value = self.exp_input.currentText()
        exp_years = float(exp_value) if exp_value != "10+" else 10
        
        saved_resume_path = ""
        if hasattr(self, 'resume_path') and self.resume_path:
            resume_dir = "uploads/resumes"
            if not os.path.exists(resume_dir):
                os.makedirs(resume_dir)
            filename = f"resume_{self.user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{os.path.splitext(self.resume_path)[1]}"
            saved_resume_path = os.path.join(resume_dir, filename)
            shutil.copy2(self.resume_path, saved_resume_path)
        
        success = self.db.create_seeker_profile(
            self.user_id, first_name, last_name,
            self.phone_input.text(), self.city_input.text(),
            skills, exp_years,
            self.education_input.toPlainText(),
            self.certifications_input.toPlainText(),
            saved_resume_path, "", "", ""
        )
        
        if success:
            QMessageBox.information(self, "Success", "Profile saved successfully!")
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Failed to save profile")
    
    def edit_profile(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Edit Profile")
        dialog.setMinimumSize(600, 700)
        dialog.setWindowModality(Qt.ApplicationModal)
        dialog.setStyleSheet(f"background-color: {COLORS['background']};")
        
        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")
        
        content = QWidget()
        form_layout = QGridLayout(content)
        form_layout.setSpacing(10)
        form_layout.setColumnStretch(1, 1)
        
        # Create input widgets
        first_name = QLineEdit(self.seeker.get('first_name', ''))
        last_name = QLineEdit(self.seeker.get('last_name', ''))
        phone = QLineEdit(self.seeker.get('phone', ''))
        city = QLineEdit(self.seeker.get('city', ''))
        skills = QLineEdit(self.seeker.get('skills', ''))
        
        # Experience combo box
        exp_combo = QComboBox()
        exp_combo.addItems(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10+"])
        current_exp = int(self.seeker.get('experience_years', 0))
        if current_exp <= 9:
            exp_combo.setCurrentText(str(current_exp))
        else:
            exp_combo.setCurrentText("10+")
        exp_combo.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        
        education = QTextEdit(self.seeker.get('education', ''))
        education.setMaximumHeight(80)
        education.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        
        certifications = QTextEdit(self.seeker.get('certifications', ''))
        certifications.setMaximumHeight(80)
        certifications.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        
        row = 0
        
        # Personal Information Section
        personal_title = QLabel("📋 PERSONAL INFORMATION")
        personal_title.setFont(QFont("Arial", 12, QFont.Bold))
        personal_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
        form_layout.addWidget(personal_title, row, 0, 1, 2)
        row += 1
        
        # First Name
        form_layout.addWidget(QLabel("First Name:"), row, 0)
        first_name.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_layout.addWidget(first_name, row, 1)
        row += 1
        
        # Last Name
        form_layout.addWidget(QLabel("Last Name:"), row, 0)
        last_name.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_layout.addWidget(last_name, row, 1)
        row += 1
        
        # Phone
        form_layout.addWidget(QLabel("Phone:"), row, 0)
        phone.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_layout.addWidget(phone, row, 1)
        row += 1
        
        # City
        form_layout.addWidget(QLabel("City:"), row, 0)
        city.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_layout.addWidget(city, row, 1)
        row += 1
        
        # Professional Information Section
        prof_title = QLabel("💼 PROFESSIONAL INFORMATION")
        prof_title.setFont(QFont("Arial", 12, QFont.Bold))
        prof_title.setStyleSheet(f"color: {COLORS['primary']}; margin-top: 10px;")
        form_layout.addWidget(prof_title, row, 0, 1, 2)
        row += 1
        
        # Skills
        form_layout.addWidget(QLabel("Skills (comma separated):"), row, 0)
        skills.setStyleSheet("padding: 8px; border-radius: 6px; border: 1px solid #14213D;")
        form_layout.addWidget(skills, row, 1)
        row += 1
        
        # Experience
        form_layout.addWidget(QLabel("Experience (years):"), row, 0)
        form_layout.addWidget(exp_combo, row, 1)
        row += 1
        
        # Education
        form_layout.addWidget(QLabel("Education:"), row, 0)
        form_layout.addWidget(education, row, 1)
        row += 1
        
        # Certifications
        form_layout.addWidget(QLabel("Certifications:"), row, 0)
        form_layout.addWidget(certifications, row, 1)
        
        scroll.setWidget(content)
        layout.addWidget(scroll)
        
        btn_layout = QHBoxLayout()
        
        def save_changes():
            exp_value = exp_combo.currentText()
            exp_years = float(exp_value) if exp_value != "10+" else 10
            
            success = self.db.update_seeker_profile(
                self.user_id,
                first_name.text(), last_name.text(),
                phone.text(), city.text(),
                skills.text(), exp_years,
                education.toPlainText(),
                certifications.toPlainText()
            )
            
            if success:
                QMessageBox.information(dialog, "Success", "Profile updated successfully!")
                dialog.accept()
                self.close()
                # Reopen profile window with updated data
                new_profile = ProfileWindow(self.db, self.user_id)
                new_profile.show()
            else:
                QMessageBox.warning(dialog, "Error", "Failed to update profile")
        
        save_btn = QPushButton("SAVE CHANGES")
        save_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['success']};
                color: white;
                padding: 10px;
                border-radius: 6px;
                font-weight: bold;
            }}
        """)
        save_btn.clicked.connect(save_changes)
        btn_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['error']};
                color: white;
                padding: 10px;
                border-radius: 6px;
            }}
        """)
        cancel_btn.clicked.connect(dialog.reject)
        btn_layout.addWidget(cancel_btn)
        
        layout.addLayout(btn_layout)
        
        dialog.exec_()
    
    def upload_resume(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Resume", "", "PDF Files (*.pdf);;Word Files (*.docx);;All Files (*)"
        )
        if file_path:
            try:
                resume_dir = "uploads/resumes"
                if not os.path.exists(resume_dir):
                    os.makedirs(resume_dir)
                
                file_extension = os.path.splitext(file_path)[1]
                filename = f"resume_{self.user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{file_extension}"
                saved_path = os.path.join(resume_dir, filename)
                shutil.copy2(file_path, saved_path)
                
                cursor = self.db.conn.cursor()
                cursor.execute("""
                    UPDATE job_seekers 
                    SET resume_path = %s
                    WHERE user_id = %s
                """, (saved_path, self.user_id))
                self.db.conn.commit()
                cursor.close()
                
                QMessageBox.information(self, "Success", "Resume uploaded successfully!")
                self.close()
                new_profile = ProfileWindow(self.db, self.user_id)
                new_profile.show()
            except Exception as e:
                print(f"Upload error: {e}")
                QMessageBox.warning(self, "Error", f"Failed to upload resume: {str(e)}")
    
    def view_resume(self):
        if self.seeker and self.seeker.get('resume_path') and os.path.exists(self.seeker['resume_path']):
            os.startfile(self.seeker['resume_path'])
        else:
            QMessageBox.warning(self, "Error", "Resume file not found!")


# ============================================
# EMPLOYER PROFILE WINDOW
# ============================================
class EmployerProfileWindow(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.setWindowTitle("Company Profile")
        self.setMinimumSize(900, 700)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        self.employer = self.db.get_employer_profile(user_id)
        self.user = self.db.get_user_by_id(user_id)
        
        self.center()
        self.setup_ui()
    
    def center(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 900) // 2
        y = (screen.height() - 700) // 2
        self.setGeometry(x, y, 900, 700)
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background: transparent;")
        
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setSpacing(15)
        layout.setContentsMargins(40, 30, 40, 30)
        
        title = QLabel("🏢 COMPANY PROFILE")
        title.setFont(QFont("Arial", 24, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        if not self.employer:
            no_profile = QLabel("No company profile found.")
            no_profile.setAlignment(Qt.AlignCenter)
            layout.addWidget(no_profile)
        else:
            # Three column layout for company info
            columns_container = QWidget()
            columns_layout = QHBoxLayout(columns_container)
            columns_layout.setSpacing(20)
            
            # Column 1 - Basic Info
            col1 = QFrame()
            col1.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['card']};
                    border-radius: 10px;
                    padding: 15px;
                }}
            """)
            col1_layout = QVBoxLayout(col1)
            
            col1_title = QLabel("📋 BASIC INFORMATION")
            col1_title.setFont(QFont("Arial", 12, QFont.Bold))
            col1_title.setStyleSheet(f"color: {COLORS['primary']}; margin-bottom: 10px;")
            col1_layout.addWidget(col1_title)
            
            basic_info = [
                ("Company Name", self.employer.get('company_name', 'Not set')),
                ("Email", self.user['email'] if self.user else "N/A"),
                ("Industry", self.employer.get('industry', 'Not set')),
                ("Location", self.employer.get('location', 'Not set')),
            ]
            
            for label, value in basic_info:
                info_widget = QLabel(f"<b>{label}:</b><br>{value}")
                info_widget.setStyleSheet(f"""
                    color: {COLORS['text']};
                    padding: 8px;
                    background-color: {COLORS['background']};
                    border-radius: 5px;
                    margin: 2px;
                """)
                info_widget.setWordWrap(True)
                col1_layout.addWidget(info_widget)
            
            col1_layout.addStretch()
            columns_layout.addWidget(col1, 1)
            
            # Column 2 - Contact & Details
            col2 = QFrame()
            col2.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['card']};
                    border-radius: 10px;
                    padding: 15px;
                }}
            """)
            col2_layout = QVBoxLayout(col2)
            
            col2_title = QLabel("📞 CONTACT & DETAILS")
            col2_title.setFont(QFont("Arial", 12, QFont.Bold))
            col2_title.setStyleSheet(f"color: {COLORS['primary']}; margin-bottom: 10px;")
            col2_layout.addWidget(col2_title)
            
            contact_info = [
                ("Contact Phone", self.employer.get('contact_phone', 'Not set')),
                ("Website", self.employer.get('website_url', 'Not set')),
                ("Company Size", self.employer.get('company_size', 'Not set')),
                ("Founded Year", str(self.employer.get('founded_year', 'Not set')) if self.employer.get('founded_year') else 'Not set'),
            ]
            
            for label, value in contact_info:
                info_widget = QLabel(f"<b>{label}:</b><br>{value}")
                info_widget.setStyleSheet(f"""
                    color: {COLORS['text']};
                    padding: 8px;
                    background-color: {COLORS['background']};
                    border-radius: 5px;
                    margin: 2px;
                """)
                info_widget.setWordWrap(True)
                col2_layout.addWidget(info_widget)
            
            # Verification Status
            verified_status = QLabel(f"<b>Verified:</b><br>{'✓ Yes' if self.employer.get('is_verified') else '✗ No'}")
            verified_status.setStyleSheet(f"""
                color: {COLORS['text']};
                padding: 8px;
                background-color: {COLORS['background']};
                border-radius: 5px;
                margin: 2px;
            """)
            col2_layout.addWidget(verified_status)
            
            col2_layout.addStretch()
            columns_layout.addWidget(col2, 1)
            
            # Column 3 - Description
            col3 = QFrame()
            col3.setStyleSheet(f"""
                QFrame {{
                    background-color: {COLORS['card']};
                    border-radius: 10px;
                    padding: 15px;
                }}
            """)
            col3_layout = QVBoxLayout(col3)
            
            col3_title = QLabel("📝 DESCRIPTION")
            col3_title.setFont(QFont("Arial", 12, QFont.Bold))
            col3_title.setStyleSheet(f"color: {COLORS['primary']}; margin-bottom: 10px;")
            col3_layout.addWidget(col3_title)
            
            desc_widget = QLabel(self.employer.get('company_description', 'Not set'))
            desc_widget.setStyleSheet(f"""
                color: {COLORS['text']};
                padding: 8px;
                background-color: {COLORS['background']};
                border-radius: 5px;
                margin: 2px;
            """)
            desc_widget.setWordWrap(True)
            col3_layout.addWidget(desc_widget)
            
            col3_layout.addStretch()
            columns_layout.addWidget(col3, 1)
            
            layout.addWidget(columns_container)
        
        close_btn = QPushButton("CLOSE")
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['error']};
                color: white;
                padding: 10px;
                border-radius: 6px;
            }}
        """)
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)
        
        scroll.setWidget(content)
        main_layout = QVBoxLayout(central)
        main_layout.addWidget(scroll)