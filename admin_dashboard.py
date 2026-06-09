from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS
from datetime import datetime
import os, json


class AdminDashboard(QMainWindow):
    def __init__(self, db, admin_id):
        super().__init__()
        self.db = db
        self.admin_id = admin_id
        self.setWindowTitle("Admin Dashboard – Job Portal")
        self.setMinimumSize(1100, 700)
        self.resize(1250, 800)
        self.setStyleSheet(f"background-color:{COLORS['background']};")
        self.center()
        self.setup_ui()
        self.load_stats()
        self.load_users()
        self.load_jobs()

    def center(self):
        sg = QApplication.primaryScreen().geometry()
        self.setGeometry((sg.width()-1250)//2, (sg.height()-800)//2, 1250, 800)

    # ── UI ─────────────────────────────────────────────────────────────────────
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border:none;background:transparent;")
        sc = QWidget()
        ml = QVBoxLayout(sc)
        ml.setSpacing(18)
        ml.setContentsMargins(28, 28, 28, 28)

        # ── Header ─────────────────────────────────────────────────────────────
        hdr = QFrame()
        hdr.setStyleSheet(f"background-color:{COLORS['primary']};border-radius:14px;")
        hdr.setFixedHeight(68)
        hl = QHBoxLayout(hdr)
        hl.setContentsMargins(18, 0, 18, 0)
        t = QLabel("👑  ADMIN DASHBOARD")
        t.setFont(QFont("Arial", 20, QFont.Bold))
        t.setStyleSheet(f"color:{COLORS['accent']};")
        hl.addWidget(t)
        hl.addStretch()
        lb = QPushButton("🚪 LOGOUT")
        lb.setCursor(Qt.PointingHandCursor)
        lb.setStyleSheet(
            f"background-color:{COLORS['error']};color:white;"
            f"padding:8px 20px;border-radius:8px;font-weight:bold;"
        )
        lb.clicked.connect(self.logout)
        hl.addWidget(lb)
        ml.addWidget(hdr)

        # ── Stat cards ─────────────────────────────────────────────────────────
        sf = QFrame()
        sl = QHBoxLayout(sf)
        sl.setSpacing(18)
        self.users_card    = self._stat_card("👥 Total Users",      "0")
        self.jobs_card     = self._stat_card("💼 Active Jobs",      "0")
        self.apps_card     = self._stat_card("📋 Applications",     "0")
        self.verified_card = self._stat_card("✅ Verified Employers","0")
        for c in [self.users_card, self.jobs_card, self.apps_card, self.verified_card]:
            sl.addWidget(c)
        ml.addWidget(sf)

        # ── Action buttons ─────────────────────────────────────────────────────
        def _btn(label, slot, bg, fg=None):
            b = QPushButton(label)
            b.setCursor(Qt.PointingHandCursor)
            b.setStyleSheet(
                f"background-color:{bg};color:{fg or 'white'};"
                f"padding:9px 16px;border-radius:8px;font-weight:bold;font-size:12px;"
            )
            b.clicked.connect(slot)
            return b

        r1 = QHBoxLayout()
        r1.setSpacing(10)
        r1.addWidget(_btn("✓ VERIFY EMPLOYER",      self.verify_employer,      COLORS['success']))
        r1.addWidget(_btn("🏢 VIEW EMPLOYER",       self.view_employer_profile, COLORS['secondary']))
        r1.addWidget(_btn("🔄 TOGGLE USER ACTIVE",  self.toggle_user_active,    COLORS['info']))
        r1.addWidget(_btn("🗑️ DELETE USER",         self.delete_user,           COLORS['error']))
        r1.addWidget(_btn("📋 DELETE JOB",          self.delete_job,            COLORS['warning'], COLORS['primary']))
        ml.addLayout(r1)

        r2 = QHBoxLayout()
        r2.setSpacing(10)
        r2.addWidget(_btn("💾 CREATE BACKUP",    self.create_backup,  COLORS['primary']))
        r2.addWidget(_btn("📁 VIEW BACKUPS",     self.view_backups,   COLORS['secondary']))
        r2.addWidget(_btn("📄 EXPORT USER DATA", self.export_user_data, COLORS['secondary']))
        r2.addWidget(_btn("🔒 GDPR ANONYMIZE",   self.gdpr_anonymize, COLORS['warning'], COLORS['primary']))
        r2.addWidget(_btn("🔄 REFRESH ALL",      self.refresh_all,    COLORS['secondary']))
        ml.addLayout(r2)

        # ── Search bar ─────────────────────────────────────────────────────────
        search_row = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔎 Search users by name, email, or role…")
        self.search_input.setStyleSheet(
            "padding:9px 14px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;"
        )
        self.search_input.textChanged.connect(self._filter_users)
        search_row.addWidget(self.search_input)
        ml.addLayout(search_row)

        # ── Tabs ───────────────────────────────────────────────────────────────
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(f"""
            QTabWidget::pane {{ background-color:{COLORS['background']};border:none; }}
            QTabBar::tab {{
                background-color:{COLORS['card']};color:{COLORS['primary']};
                padding:9px 22px;margin:4px;border-radius:8px;font-weight:bold;
            }}
            QTabBar::tab:selected {{ background-color:{COLORS['secondary']};color:white; }}
        """)

        # Users tab
        ut = QWidget()
        ul = QVBoxLayout(ut)
        self.users_list = self._list_widget()
        ul.addWidget(self.users_list)
        self.tabs.addTab(ut, "👥 USERS")

        # Jobs tab
        jt = QWidget()
        jl = QVBoxLayout(jt)
        self.jobs_list = self._list_widget()
        jl.addWidget(self.jobs_list)

        # Job search
        js_row = QHBoxLayout()
        self.job_search = QLineEdit()
        self.job_search.setPlaceholderText("🔎 Search jobs by title or company…")
        self.job_search.setStyleSheet(
            "padding:8px 12px;border-radius:8px;border:1.5px solid #14213D;font-size:13px;"
        )
        self.job_search.textChanged.connect(self._filter_jobs)
        js_row.addWidget(self.job_search)
        jl.addLayout(js_row)
        self.tabs.addTab(jt, "💼 JOBS")

        # Applications tab
        apt = QWidget()
        apl = QVBoxLayout(apt)
        self.all_apps_list = self._list_widget()
        apl.addWidget(self.all_apps_list)
        self.tabs.addTab(apt, "📋 ALL APPLICATIONS")

        ml.addWidget(self.tabs)
        scroll.setWidget(sc)
        outer = QVBoxLayout(central)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(scroll)

    # ── Helper method to convert row to dictionary ─────────────────────────────
    def _row_to_dict(self, cursor, row):
        """Convert a database row to dictionary using column names"""
        if not row:
            return None
        columns = [desc[0] for desc in cursor.description]
        return dict(zip(columns, row))

    def _fetch_dict(self, cursor):
        """Fetch all rows as dictionaries"""
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        return [dict(zip(columns, row)) for row in rows]

    # ── data loading ───────────────────────────────────────────────────────────
    def load_stats(self):
        try:
            s = self.db.get_statistics()
            self.users_card.layout().itemAt(0).widget().setText(str(s.get('users', 0)))
            self.jobs_card.layout().itemAt(0).widget().setText(str(s.get('jobs', 0)))
            self.apps_card.layout().itemAt(0).widget().setText(str(s.get('applications', 0)))
            self.verified_card.layout().itemAt(0).widget().setText(str(s.get('verified_employers', 0)))
        except Exception as e:
            print(f"Load stats error: {e}")

    def load_users(self):
        self._all_users = self.db.get_all_users()
        self._render_users(self._all_users)

    def _render_users(self, users):
        self.users_list.clear()
        for u in users:
            active = "🟢 Active" if u.get('is_active', 1) else "🔴 Inactive"
            last = str(u.get('last_login', ''))[:16] if u.get('last_login') else "Never"
            text = (
                f"{u['name']}  ({u['role'].upper()})\n"
                f"📧 {u['email']}  |  {active}  |  Last login: {last}"
            )
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, u)
            self.users_list.addItem(item)

    def _filter_users(self):
        kw = self.search_input.text().lower()
        if not kw:
            self._render_users(self._all_users)
            return
        filtered = [u for u in self._all_users
                    if kw in u.get('name','').lower()
                    or kw in u.get('email','').lower()
                    or kw in u.get('role','').lower()]
        self._render_users(filtered)

    def load_jobs(self):
        self._all_jobs = self.db.get_all_jobs_admin()
        self._render_jobs(self._all_jobs)
        self._load_all_applications()

    def _render_jobs(self, jobs):
        self.jobs_list.clear()
        for job in jobs:
            status = "✅ Active" if job.get('is_active', 1) else "🔴 Closed"
            posted = str(job.get('posted_date', ''))[:10]
            text = (
                f"{job['title']}  –  {job['company_name']}\n"
                f"📍 {job.get('location','')}  |  {status}  |  "
                f"📋 {job.get('total_apps', 0)} apps  |  📅 {posted}"
            )
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, job)
            self.jobs_list.addItem(item)

    def _filter_jobs(self):
        kw = self.job_search.text().lower()
        if not kw:
            self._render_jobs(self._all_jobs)
            return
        filtered = [j for j in self._all_jobs
                    if kw in j.get('title','').lower()
                    or kw in j.get('company_name','').lower()]
        self._render_jobs(filtered)

    def _load_all_applications(self):
        try:
            self.all_apps_list.clear()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT a.application_id, a.app_status, a.applied_date,
                       j.title as job_title, e.company_name,
                       js.first_name, js.last_name, u.email
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                JOIN employers e ON j.employer_id = e.employer_id
                JOIN job_seekers js ON a.seeker_id = js.seeker_id
                JOIN users u ON js.user_id = u.user_id
                ORDER BY a.applied_date DESC
                LIMIT 200
            """)
            apps = self._fetch_dict(cursor)
            cursor.close()
            for app in apps:
                dt = str(app.get('applied_date', ''))[:10]
                text = (
                    f"{app['job_title']}  –  {app['company_name']}\n"
                    f"👤 {app['first_name']} {app['last_name']}  |  📧 {app['email']}\n"
                    f"📊 {app['app_status']}  |  📅 {dt}"
                )
                self.all_apps_list.addItem(text)
            if not apps:
                self.all_apps_list.addItem("No applications in the system yet.")
        except Exception as e:
            self.all_apps_list.addItem(f"Error loading applications: {e}")

    def refresh_all(self):
        self.load_stats()
        self.load_users()
        self.load_jobs()
        QMessageBox.information(self, "✅ Refreshed", "All data refreshed successfully.")

    # ── admin actions ──────────────────────────────────────────────────────────
    def _selected_user(self):
        item = self.users_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Please select a user first.")
            return None
        return item.data(Qt.UserRole)

    def _selected_job(self):
        item = self.jobs_list.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Please select a job first.")
            return None
        return item.data(Qt.UserRole)

    def verify_employer(self):
        user = self._selected_user()
        if not user: 
            return
        if user.get('role') != 'employer':
            QMessageBox.warning(self, "Error", "Selected user is not an employer.")
            return
        try:
            cursor = self.db.conn.cursor()
            cursor.execute("SELECT employer_id FROM employers WHERE user_id=%s", (user['user_id'],))
            row = cursor.fetchone()
            cursor.close()
            if row and self.db.verify_employer(row[0]):
                QMessageBox.information(self, "✅ Verified", f"{user['name']} is now verified.")
                self.load_users()
            else:
                QMessageBox.warning(self, "Error", "Failed to verify employer.")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def view_employer_profile(self):
        """View employer profile details - FIXED: No dictionary=True"""
        user = self._selected_user()
        if not user:
            return
        
        if user.get('role') != 'employer':
            QMessageBox.warning(self, "Error", "Selected user is not an employer.")
            return
        
        try:
            # Get employer details - WITHOUT dictionary=True
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT u.*, e.* 
                FROM users u 
                JOIN employers e ON u.user_id = e.user_id 
                WHERE u.user_id = %s AND u.role = 'employer'
            """, (user['user_id'],))
            
            # Convert to dictionary manually
            employer = self._row_to_dict(cursor, cursor.fetchone())
            cursor.close()
        
            if not employer:
                QMessageBox.warning(self, "Error", "Employer profile not found!")
                return
        
            # Create dialog
            dialog = QDialog(self)
            dialog.setWindowTitle(f"Employer Profile - {employer.get('company_name', 'N/A')}")
            dialog.setMinimumSize(650, 750)
            dialog.setStyleSheet(f"background-color: {COLORS['background']};")
        
            layout = QVBoxLayout(dialog)
            layout.setContentsMargins(20, 20, 20, 20)
        
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setStyleSheet("border: none; background: transparent;")
        
            content = QWidget()
            content.setStyleSheet(f"background-color: {COLORS['background']};")
            form_layout = QFormLayout(content)
            form_layout.setSpacing(12)
            form_layout.setLabelAlignment(Qt.AlignRight)
        
            # Set styles
            value_style = f"color: {COLORS['text']}; padding: 8px; background-color: {COLORS['card']}; border-radius: 6px;"
        
            # Company Information Section
            title = QLabel("🏢 COMPANY INFORMATION")
            title.setFont(QFont("Arial", 14, QFont.Bold))
            title.setStyleSheet(f"color: {COLORS['primary']}; margin: 10px 0 5px 0;")
            form_layout.addRow(title)
        
            form_layout.addRow("Company Name:", QLabel(str(employer.get('company_name', 'N/A'))))
            form_layout.addRow("Industry:", QLabel(str(employer.get('industry', 'N/A'))))
            form_layout.addRow("Location:", QLabel(str(employer.get('location', 'N/A'))))
            form_layout.addRow("Company Size:", QLabel(str(employer.get('company_size', 'N/A'))))
            form_layout.addRow("Founded Year:", QLabel(str(employer.get('founded_year', 'N/A'))))
        
            # Contact Information Section
            title2 = QLabel("📞 CONTACT INFORMATION")
            title2.setFont(QFont("Arial", 14, QFont.Bold))
            title2.setStyleSheet(f"color: {COLORS['primary']}; margin: 15px 0 5px 0;")
            form_layout.addRow(title2)
        
            form_layout.addRow("Email:", QLabel(str(employer.get('email', 'N/A'))))
            form_layout.addRow("Contact Phone:", QLabel(str(employer.get('contact_phone', 'N/A'))))
            
            website = employer.get('website_url', 'N/A')
            website_label = QLabel(str(website))
            website_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
            form_layout.addRow("Website:", website_label)
        
            # Social Media Section
            title3 = QLabel("🌐 SOCIAL MEDIA")
            title3.setFont(QFont("Arial", 14, QFont.Bold))
            title3.setStyleSheet(f"color: {COLORS['primary']}; margin: 15px 0 5px 0;")
            form_layout.addRow(title3)
        
            form_layout.addRow("Logo URL:", QLabel(str(employer.get('logo_url', 'N/A'))))
            form_layout.addRow("Twitter:", QLabel(str(employer.get('twitter_url', 'N/A'))))
            form_layout.addRow("LinkedIn:", QLabel(str(employer.get('linkedin_url', 'N/A'))))
        
            # Description Section
            title4 = QLabel("📝 COMPANY DESCRIPTION")
            title4.setFont(QFont("Arial", 14, QFont.Bold))
            title4.setStyleSheet(f"color: {COLORS['primary']}; margin: 15px 0 5px 0;")
            form_layout.addRow(title4)
        
            desc_text = employer.get('company_description', 'No description provided.')
            desc_label = QLabel(str(desc_text))
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet(value_style)
            desc_label.setMinimumHeight(80)
            desc_label.setMaximumHeight(150)
            desc_label.setAlignment(Qt.AlignTop)
            form_layout.addRow("Description:", desc_label)
        
            # Verification Status Section
            title5 = QLabel("✅ VERIFICATION STATUS")
            title5.setFont(QFont("Arial", 14, QFont.Bold))
            title5.setStyleSheet(f"color: {COLORS['primary']}; margin: 15px 0 5px 0;")
            form_layout.addRow(title5)
        
            is_verified = employer.get('is_verified', False)
            verified_text = "✓ Verified" if is_verified else "✗ Not Verified"
            verified_color = COLORS['success'] if is_verified else COLORS['error']
            verified_label = QLabel(verified_text)
            verified_label.setStyleSheet(f"color: {verified_color}; font-weight: bold; padding: 5px;")
            form_layout.addRow("Status:", verified_label)
        
            scroll.setWidget(content)
            layout.addWidget(scroll)
        
            # Button layout
            button_layout = QHBoxLayout()
            
            # Close button
            close_btn = QPushButton("CLOSE")
            close_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['primary']};
                    color: white;
                    padding: 10px 20px;
                    border-radius: 8px;
                    font-size: 14px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {COLORS['secondary']};
                }}
            """)
            close_btn.clicked.connect(dialog.accept)
            button_layout.addStretch()
            button_layout.addWidget(close_btn)
            button_layout.addStretch()
            layout.addLayout(button_layout)
        
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load employer profile: {str(e)}")

    def toggle_user_active(self):
        user = self._selected_user()
        if not user: 
            return
        if user.get('user_id') == self.admin_id:
            QMessageBox.warning(self, "Error", "You cannot deactivate yourself.")
            return
        current = bool(user.get('is_active', 1))
        action = "deactivate" if current else "activate"
        reply = QMessageBox.question(
            self, "Confirm", f"Are you sure you want to {action} '{user['name']}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.db.toggle_user_active(user['user_id'], not current):
                QMessageBox.information(self, "✅ Done", f"User {action}d successfully.")
                self.load_users()
                self.load_stats()
            else:
                QMessageBox.warning(self, "Error", "Operation failed.")

    def delete_user(self):
        user = self._selected_user()
        if not user: 
            return
        if user.get('user_id') == self.admin_id:
            QMessageBox.warning(self, "Error", "You cannot delete yourself.")
            return
        reply = QMessageBox.question(
            self, "⚠️ Confirm Delete",
            f"Permanently delete '{user['name']}'?\nThis cannot be undone.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.db.delete_user(user['user_id']):
                QMessageBox.information(self, "✅ Deleted", "User deleted.")
                self.refresh_all()
            else:
                QMessageBox.warning(self, "Error", "Failed to delete user.")

    def delete_job(self):
        self.tabs.setCurrentIndex(1)
        job = self._selected_job()
        if not job:
            return
        reply = QMessageBox.question(
            self, "⚠️ Confirm Delete",
            f"Delete job '{job.get('title','')}' at {job.get('company_name','')}?\n"
            "All applications for this job will also be removed.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.db.delete_job(job['job_id']):
                QMessageBox.information(self, "✅ Deleted", "Job deleted.")
                self.refresh_all()
            else:
                QMessageBox.warning(self, "Error", "Failed to delete job.")

    def export_user_data(self):
        user = self._selected_user()
        if not user: 
            return
        try:
            data = self.db.export_user_data(user['user_id'])
        except Exception:
            data = None
        if not data:
            QMessageBox.warning(self, "Error", "Failed to export user data.")
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Export User Data", f"user_{user['user_id']}_export.json", "JSON (*.json)"
        )
        if path:
            def _serial(obj):
                if hasattr(obj, 'isoformat'):
                    return obj.isoformat()
                return str(obj)
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, default=_serial, indent=2)
            QMessageBox.information(self, "✅ Exported", f"Data exported to:\n{path}")

    def gdpr_anonymize(self):
        user = self._selected_user()
        if not user: 
            return
        reply = QMessageBox.question(
            self, "⚠️ GDPR Anonymise",
            f"Permanently anonymise ALL personal data for '{user['name']}'?\n"
            "This is irreversible.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if self.db.anonymize_user_data(user['user_id']):
                QMessageBox.information(self, "✅ Done", "User data anonymised.")
                self.load_users()
            else:
                QMessageBox.warning(self, "Error", "Anonymisation failed.")

    def create_backup(self):
        try:
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            bfile = f"jobportal_backup_{ts}.sql"
            cursor = self.db.conn.cursor()
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            with open(bfile, 'w', encoding='utf-8') as f:
                f.write(f"-- Job Portal Backup  |  {datetime.now()}\n")
                f.write("SET FOREIGN_KEY_CHECKS=0;\n\n")
                for trow in tables:
                    tname = trow[0]  # Access by index instead of dict
                    cursor.execute(f"SHOW CREATE TABLE `{tname}`")
                    cr = cursor.fetchone()
                    if cr:
                        f.write(f"\nDROP TABLE IF EXISTS `{tname}`;\n")
                        f.write(cr[1] + ";\n\n")
                    cursor.execute(f"SELECT * FROM `{tname}`")
                    rows = cursor.fetchall()
                    if rows:
                        cursor.execute(f"DESCRIBE `{tname}`")
                        cols_desc = cursor.fetchall()
                        cols = [c[0] for c in cols_desc]  # Access by index
                        cols_s = ', '.join(f'`{c}`' for c in cols)
                        for row in rows:
                            vals = []
                            for i, col in enumerate(cols):
                                v = row[i]  # Access by index
                                if v is None:
                                    vals.append('NULL')
                                elif isinstance(v, str):
                                    vals.append("'" + v.replace("'", "''") + "'")
                                elif isinstance(v, datetime):
                                    vals.append(f"'{v.strftime('%Y-%m-%d %H:%M:%S')}'")
                                else:
                                    vals.append(str(v))
                            f.write(f"INSERT INTO `{tname}` ({cols_s}) VALUES ({', '.join(vals)});\n")
                        f.write("\n")
                f.write("SET FOREIGN_KEY_CHECKS=1;\n")
            cursor.close()
            sz = os.path.getsize(bfile) / (1024*1024)
            try:
                self.db.create_backup_record(bfile, os.path.getsize(bfile), 'full', self.admin_id)
            except:
                pass
            QMessageBox.information(
                self, "✅ Backup Created",
                f"Backup saved!\n\n📁 File: {bfile}\n💾 Size: {sz:.2f} MB\n📂 {os.getcwd()}"
            )
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Backup failed: {e}")

    def view_backups(self):
        try:
            backups = self.db.get_backup_records()
        except Exception:
            backups = []
        dialog = QDialog(self)
        dialog.setWindowTitle("Backup History")
        dialog.setMinimumSize(600, 420)
        dialog.setStyleSheet(f"background-color:{COLORS['background']};")
        lay = QVBoxLayout(dialog)
        lay.setContentsMargins(20, 20, 20, 20)
        lay.setSpacing(14)
        
        title = QLabel("📁 BACKUP HISTORY")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet(f"color:{COLORS['primary']};")
        title.setAlignment(Qt.AlignCenter)
        lay.addWidget(title)
        
        if not backups:
            lay.addWidget(QLabel("No backups found. Use 'CREATE BACKUP' to make one."))
        else:
            bl = self._list_widget()
            for b in backups:
                sz = b.get('backup_size', 0)/(1024*1024)
                item = QListWidgetItem(
                    f"📅 {str(b.get('created_at', ''))[:16]}\n"
                    f"📁 {b['backup_filename']}\n"
                    f"💾 {sz:.2f} MB"
                )
                item.setData(Qt.UserRole, b)
                bl.addItem(item)
            lay.addWidget(bl)
            br = QHBoxLayout()
            rb = QPushButton("🔄 Restore Selected")
            rb.setStyleSheet(f"background-color:{COLORS['warning']};color:{COLORS['primary']};padding:8px;border-radius:8px;font-weight:bold;")
            rb.clicked.connect(lambda: self.restore_backup(bl.currentItem(), dialog))
            br.addWidget(rb)
            cb2 = QPushButton("Close")
            cb2.setStyleSheet(f"background-color:{COLORS['error']};color:white;padding:8px;border-radius:8px;")
            cb2.clicked.connect(dialog.close)
            br.addWidget(cb2)
            lay.addLayout(br)
        dialog.exec_()

    def restore_backup(self, item, dialog):
        if not item:
            QMessageBox.warning(self, "Error", "Select a backup first.")
            return
        bfile = item.data(Qt.UserRole).get('backup_filename')
        if not os.path.exists(bfile):
            QMessageBox.warning(self, "Error", f"File not found:\n{bfile}")
            return
        reply = QMessageBox.question(
            self, "⚠️ Restore",
            f"This will OVERWRITE the current database.\nRestore from:\n{bfile}",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            try:
                with open(bfile, 'r', encoding='utf-8') as f:
                    sql = f.read()
                cursor = self.db.conn.cursor()
                cursor.execute("SET FOREIGN_KEY_CHECKS=0")
                for stmt in sql.split(';'):
                    stmt = stmt.strip()
                    if stmt and not stmt.startswith('--'):
                        try:
                            cursor.execute(stmt)
                        except:
                            pass
                cursor.execute("SET FOREIGN_KEY_CHECKS=1")
                self.db.conn.commit()
                cursor.close()
                QMessageBox.information(self, "✅ Restored", "Database restored.")
                dialog.close()
                self.refresh_all()
            except Exception as e:
                QMessageBox.warning(self, "Error", str(e))

    def logout(self):
        self.close()
        from login_window import LoginWindow
        self.login_win = LoginWindow()
        self.login_win.show()

    # ── helpers ────────────────────────────────────────────────────────────────
    @staticmethod
    def _stat_card(label, value):
        card = QFrame()
        card.setMinimumWidth(150)
        card.setStyleSheet("QFrame{background-color:white;border-radius:14px;}")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(18, 14, 18, 14)
        vl = QLabel(value)
        vl.setFont(QFont("Arial", 28, QFont.Bold))
        vl.setStyleSheet(f"color:{COLORS['accent']};")
        vl.setAlignment(Qt.AlignCenter)
        lay.addWidget(vl)
        nl = QLabel(label)
        nl.setStyleSheet(f"color:{COLORS['primary']};font-size:12px;")
        nl.setAlignment(Qt.AlignCenter)
        nl.setWordWrap(True)
        lay.addWidget(nl)
        return card

    @staticmethod
    def _list_widget():
        lw = QListWidget()
        lw.setStyleSheet(f"""
            QListWidget {{
                background-color:{COLORS['card']};
                border-radius:10px;
                padding:8px;
                min-height:280px;
            }}
            QListWidget::item {{
                background-color:white;
                margin:4px;
                padding:10px;
                border-radius:8px;
                border-left:4px solid {COLORS['accent']};
            }}
            QListWidget::item:selected {{
                background-color:{COLORS['accent']};
                color:{COLORS['primary']};
            }}
        """)
        return lw