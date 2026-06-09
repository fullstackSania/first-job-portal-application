from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS

class AnalyticsWindow(QMainWindow):
    def __init__(self, db, employer_id):
        super().__init__()
        self.db = db
        self.employer_id = employer_id
        self.setWindowTitle("Analytics Dashboard")
        self.setMinimumSize(900, 700)
        self.resize(950, 750)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        self.center()
        self.setup_ui()
        self.load_analytics()
    
    def center(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - 950) // 2
        y = (screen.height() - 750) // 2
        self.setGeometry(x, y, 950, 750)
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header = QFrame()
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['primary']};
                border-radius: 15px;
            }}
        """)
        header.setFixedHeight(60)
        header_layout = QHBoxLayout(header)
        
        title = QLabel("📊 ANALYTICS DASHBOARD")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['accent']};")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        close_btn = QPushButton("CLOSE")
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['error']};
                color: white;
                padding: 6px 20px;
                border-radius: 8px;
                font-weight: bold;
            }}
        """)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)
        
        main_layout.addWidget(header)
        
        # Stats Cards Row
        stats_frame = QFrame()
        stats_layout = QHBoxLayout(stats_frame)
        stats_layout.setSpacing(15)
        
        self.jobs_card = self.create_stat_card("📋 Total Jobs", "0")
        stats_layout.addWidget(self.jobs_card)
        
        self.apps_card = self.create_stat_card("📌 Applications", "0")
        stats_layout.addWidget(self.apps_card)
        
        self.hires_card = self.create_stat_card("✅ Total Hires", "0")
        stats_layout.addWidget(self.hires_card)
        
        self.views_card = self.create_stat_card("👁️ Total Views", "0")
        stats_layout.addWidget(self.views_card)
        
        main_layout.addWidget(stats_frame)
        
        # Applications by Status Section
        status_frame = QFrame()
        status_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 15px;
                padding: 15px;
            }}
        """)
        status_layout = QVBoxLayout(status_frame)
        
        status_title = QLabel("📊 APPLICATIONS BY STATUS")
        status_title.setFont(QFont("Arial", 14, QFont.Bold))
        status_title.setStyleSheet(f"color: {COLORS['primary']};")
        status_layout.addWidget(status_title)
        
        # Create a grid for status cards
        status_grid = QGridLayout()
        status_grid.setSpacing(10)
        
        self.status_cards = {}
        statuses = ["Applied", "Reviewed", "Shortlisted", "Interview", "Hired", "Rejected"]
        colors = ["#0077B6", "#00B4D8", "#FCA311", "#14213D", "#2E7D32", "#C62828"]
        
        for i, (status, color) in enumerate(zip(statuses, colors)):
            row = i // 3
            col = i % 3
            card = self.create_small_stat_card(status, "0", color)
            self.status_cards[status] = card
            status_grid.addWidget(card, row, col)
        
        status_layout.addLayout(status_grid)
        main_layout.addWidget(status_frame)
        
        # Top Jobs Section
        top_jobs_frame = QFrame()
        top_jobs_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 15px;
                padding: 15px;
            }}
        """)
        top_jobs_layout = QVBoxLayout(top_jobs_frame)
        
        top_title = QLabel("🏆 TOP PERFORMING JOBS")
        top_title.setFont(QFont("Arial", 14, QFont.Bold))
        top_title.setStyleSheet(f"color: {COLORS['primary']};")
        top_jobs_layout.addWidget(top_title)
        
        self.top_jobs_list = QListWidget()
        self.top_jobs_list.setStyleSheet(f"""
            QListWidget {{
                background-color: white;
                border-radius: 10px;
                padding: 10px;
                min-height: 150px;
            }}
            QListWidget::item {{
                background-color: white;
                margin: 3px;
                padding: 10px;
                border-radius: 8px;
                border: 1px solid #ddd;
            }}
        """)
        top_jobs_layout.addWidget(self.top_jobs_list)
        
        main_layout.addWidget(top_jobs_frame)
        
        # Performance Metrics
        metrics_frame = QFrame()
        metrics_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 15px;
                padding: 15px;
            }}
        """)
        metrics_layout = QGridLayout(metrics_frame)
        
        metrics_title = QLabel("📈 PERFORMANCE METRICS")
        metrics_title.setFont(QFont("Arial", 14, QFont.Bold))
        metrics_title.setStyleSheet(f"color: {COLORS['primary']};")
        metrics_layout.addWidget(metrics_title, 0, 0, 1, 2)
        
        self.response_time_label = QLabel("⏱️ Avg Response Time: -- hours")
        self.response_time_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; padding: 10px;")
        metrics_layout.addWidget(self.response_time_label, 1, 0)
        
        self.conversion_rate_label = QLabel("📊 Conversion Rate: --%")
        self.conversion_rate_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; padding: 10px;")
        metrics_layout.addWidget(self.conversion_rate_label, 1, 1)
        
        self.apps_per_job_label = QLabel("📌 Avg Apps per Job: --")
        self.apps_per_job_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; padding: 10px;")
        metrics_layout.addWidget(self.apps_per_job_label, 2, 0)
        
        self.hire_rate_label = QLabel("🎯 Hire Rate: --%")
        self.hire_rate_label.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px; padding: 10px;")
        metrics_layout.addWidget(self.hire_rate_label, 2, 1)
        
        main_layout.addWidget(metrics_frame)
        
        # Refresh Button
        refresh_btn = QPushButton("🔄 REFRESH DATA")
        refresh_btn.setFont(QFont("Arial", 12, QFont.Bold))
        refresh_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['secondary']};
                color: white;
                padding: 10px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        refresh_btn.clicked.connect(self.load_analytics)
        main_layout.addWidget(refresh_btn)
    
    def create_stat_card(self, label, value):
        card = QFrame()
        card.setMinimumWidth(130)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 12px;
            }}
        """)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(15, 12, 15, 12)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 22, QFont.Bold))
        value_label.setStyleSheet(f"color: {COLORS['accent']};")
        value_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(value_label)
        
        name_label = QLabel(label)
        name_label.setStyleSheet(f"color: {COLORS['primary']};")
        name_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(name_label)
        
        return card
    
    def create_small_stat_card(self, label, value, color):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 5px solid {color};
            }}
        """)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(15, 10, 15, 10)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 18, QFont.Bold))
        value_label.setStyleSheet(f"color: {color};")
        value_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(value_label)
        
        name_label = QLabel(label)
        name_label.setStyleSheet(f"color: {COLORS['text']};")
        name_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(name_label)
        
        return card
    
    def load_analytics(self):
        try:
            analytics = self.db.get_employer_analytics(self.employer_id)
            
            # Update stat cards
            total_jobs = analytics.get('total_jobs', 0)
            total_applications = analytics.get('total_applications', 0)
            
            self.jobs_card.layout().itemAt(0).widget().setText(str(total_jobs))
            self.apps_card.layout().itemAt(0).widget().setText(str(total_applications))
            
            # Get hires count
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT COUNT(*) as hires 
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                WHERE j.employer_id = %s AND a.app_status = 'Hired'
            """, (self.employer_id,))
            result = cursor.fetchone()
            hires = result['hires'] if result else 0
            cursor.close()
            
            self.hires_card.layout().itemAt(0).widget().setText(str(hires))
            
            # Get total views
            cursor = self.db.conn.cursor()
            cursor.execute("SELECT SUM(views_count) as total_views FROM jobs WHERE employer_id = %s", (self.employer_id,))
            result = cursor.fetchone()
            total_views = result['total_views'] if result and result['total_views'] else 0
            cursor.close()
            self.views_card.layout().itemAt(0).widget().setText(str(total_views))
            
            # Get status counts directly
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT a.app_status, COUNT(*) as count 
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                WHERE j.employer_id = %s
                GROUP BY a.app_status
            """, (self.employer_id,))
            status_results = cursor.fetchall()
            cursor.close()
            
            status_counts = {}
            for item in status_results:
                status_counts[item['app_status']] = item['count']
            
            # Update status cards
            for status, card in self.status_cards.items():
                count = status_counts.get(status, 0)
                card.layout().itemAt(0).widget().setText(str(count))
            
            # Update top jobs list
            self.top_jobs_list.clear()
            
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT j.title, COUNT(a.application_id) as applications, j.views_count
                FROM jobs j
                LEFT JOIN applications a ON j.job_id = a.job_id
                WHERE j.employer_id = %s
                GROUP BY j.job_id
                ORDER BY applications DESC
                LIMIT 5
            """, (self.employer_id,))
            top_jobs = cursor.fetchall()
            cursor.close()
            
            if top_jobs:
                for job in top_jobs:
                    title = job.get('title', 'Unknown')
                    apps = job.get('applications', 0)
                    views = job.get('views_count', 0)
                    text = f"📌 {title}\n   Applications: {apps} | Views: {views}"
                    self.top_jobs_list.addItem(text)
            else:
                self.top_jobs_list.addItem("No jobs posted yet")
            
            # Update performance metrics
            avg_response = analytics.get('avg_response_hours', 0)
            self.response_time_label.setText(f"⏱️ Avg Response Time: {avg_response:.1f} hours")
            
            if total_applications > 0:
                conversion_rate = (hires / total_applications) * 100
                self.conversion_rate_label.setText(f"📊 Conversion Rate: {conversion_rate:.1f}%")
                
                apps_per_job = total_applications / total_jobs if total_jobs > 0 else 0
                self.apps_per_job_label.setText(f"📌 Avg Apps per Job: {apps_per_job:.1f}")
                
                hire_rate = (hires / total_jobs) * 100 if total_jobs > 0 else 0
                self.hire_rate_label.setText(f"🎯 Hire Rate: {hire_rate:.1f}%")
            else:
                self.conversion_rate_label.setText("📊 Conversion Rate: 0%")
                self.apps_per_job_label.setText("📌 Avg Apps per Job: 0")
                self.hire_rate_label.setText("🎯 Hire Rate: 0%")
                
        except Exception as e:
            print(f"Load analytics error: {e}")
            self.top_jobs_list.addItem(f"Error loading data: {str(e)}")