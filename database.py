
import pymysql
import hashlib
import os
import re
from datetime import datetime, timedelta
from db_config import DB_CONFIG

class Database:
    def __init__(self):
        self.conn = None
        self.connect()

    def connect(self):
        try:
            self.conn = pymysql.connect(
                host=DB_CONFIG['host'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                database=DB_CONFIG['database'],
                charset=DB_CONFIG['charset'],
                cursorclass=pymysql.cursors.DictCursor
            )
            return True
        except Exception as e:
            print(f"Database error: {e}")
            return False

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def validate_email_format(self, email):
        """Validate email format using regex"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    # ============ AUTHENTICATION ============
    def login(self, email, password):
        try:
            cursor = self.conn.cursor()
            hashed_pwd = self._hash_password(password)
            cursor.execute(
                "SELECT * FROM users WHERE email = %s AND password = %s AND is_active = 1",
                (email, hashed_pwd)
            )
            user = cursor.fetchone()
            if user:
                cursor.execute("UPDATE users SET last_login = NOW() WHERE user_id = %s", (user['user_id'],))
                self.conn.commit()
            cursor.close()
            return user
        except Exception as e:
            print(f"Login error: {e}")
            return None

    def register_user(self, email, password, name, role):
        try:
            cursor = self.conn.cursor()
            hashed_pwd = self._hash_password(password)
            cursor.execute(
                "INSERT INTO users (email, password, name, role) VALUES (%s, %s, %s, %s)",
                (email, hashed_pwd, name, role)
            )
            self.conn.commit()
            user_id = cursor.lastrowid
            cursor.close()
            return user_id
        except Exception as e:
            print(f"Registration error: {e}")
            return None

    def get_user_by_id(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            user = cursor.fetchone()
            cursor.close()
            return user
        except Exception as e:
            print(f"Get user error: {e}")
            return None

    # ============ JOB SEEKER ============
    def get_seeker_profile(self, user_id):
        """Get job seeker profile by user_id"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM job_seekers WHERE user_id = %s", (user_id,))
            profile = cursor.fetchone()
            cursor.close()
            return profile
        except Exception as e:
            print(f"Get seeker profile error: {e}")
            return None

    def create_seeker_profile(self, user_id, first_name, last_name, phone, city, skills, experience, 
                          education="", certifications="", resume_path="", linkedin_url="", 
                          github_url="", portfolio_url=""):
        try:
            cursor = self.conn.cursor()
            # Get email from users table
            cursor.execute("SELECT email FROM users WHERE user_id = %s", (user_id,))
            user = cursor.fetchone()
            email = user['email'] if user else ''
        
            cursor.execute("""
                INSERT INTO job_seekers (user_id, first_name, last_name, phone, city, skills, 
                    experience_years, education, certifications, resume_path, linkedin_url, 
                    github_url, portfolio_url, email, is_profile_complete)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)
            """, (user_id, first_name, last_name, phone, city, skills, experience, 
                education, certifications, resume_path, linkedin_url, github_url, portfolio_url, email))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Create seeker error: {e}")
            return False

    def get_seeker_id(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT seeker_id FROM job_seekers WHERE user_id = %s", (user_id,))
            result = cursor.fetchone()
            cursor.close()
            return result['seeker_id'] if result else None
        except Exception as e:
            print(f"Get seeker ID error: {e}")
            return None

    def update_seeker_profile(self, user_id, first_name, last_name, phone, city, skills, 
                          experience, education, certifications, linkedin_url="", 
                          github_url="", portfolio_url=""):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                UPDATE job_seekers 
                SET first_name = %s, 
                    last_name = %s, 
                    phone = %s, 
                    city = %s, 
                    skills = %s, 
                    experience_years = %s, 
                    education = %s, 
                    certifications = %s,
                    updated_at = NOW()
                WHERE user_id = %s
            """, (first_name, last_name, phone, city, skills, experience, 
                  education, certifications, user_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Update seeker error: {e}")
            return False

    def upload_resume(self, user_id, file_path):
        try:
            import os
            import shutil
        
            # Create uploads directory if not exists
            resume_dir = "uploads/resumes"
            if not os.path.exists(resume_dir):
                os.makedirs(resume_dir)
                print(f"Created directory: {resume_dir}")
        
            # Get file extension
            file_extension = os.path.splitext(file_path)[1]
        
            # Create unique filename
            filename = f"resume_{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{file_extension}"
            saved_path = os.path.join(resume_dir, filename)
        
            # Copy file to uploads folder
            shutil.copy2(file_path, saved_path)
        
            # Update database
            cursor = self.conn.cursor()
            cursor.execute("""
                UPDATE job_seekers 
                SET resume_path = %s, 
                    resume_filename = %s, 
                    updated_at = NOW()
                WHERE user_id = %s
            """, (saved_path, os.path.basename(file_path), user_id))
            self.conn.commit()
            cursor.close()
        
            print(f"Resume uploaded successfully to: {saved_path}")
            return True
        except Exception as e:
            print(f"Upload resume error: {e}")
            return False

    # ============ EMPLOYER ============
    def get_employer_profile(self, user_id):
        """Get employer profile by user_id"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM employers WHERE user_id = %s", (user_id,))
            profile = cursor.fetchone()
            cursor.close()
            return profile
        except Exception as e:
            print(f"Get employer error: {e}")
            return None

    def create_employer_profile(self, user_id, company_name, industry, location, phone, 
                                website="", company_size="", founded_year=None, description="",
                                logo_path="", twitter_url="", linkedin_url="", facebook_url=""):
        try:
            cursor = self.conn.cursor()
            # Get email from users table
            cursor.execute("SELECT email FROM users WHERE user_id = %s", (user_id,))
            user = cursor.fetchone()
            email = user['email'] if user else ''
        
            cursor.execute("""
                INSERT INTO employers (user_id, company_name, industry, location, contact_phone, 
                    website_url, company_size, founded_year, company_description, logo_path, email)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (user_id, company_name, industry, location, phone, website, 
                  company_size, founded_year, description, logo_path, email))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Create employer error: {e}")
            return False

    def get_employer_id(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT employer_id FROM employers WHERE user_id = %s", (user_id,))
            result = cursor.fetchone()
            cursor.close()
            return result['employer_id'] if result else None
        except Exception as e:
            print(f"Get employer ID error: {e}")
            return None

    def update_employer_profile(self, employer_id, company_name, industry, location, phone,
                                website="", company_size="", founded_year=None, description="",
                                logo_path="", twitter_url="", linkedin_url="", facebook_url=""):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                UPDATE employers 
                SET company_name=%s, industry=%s, location=%s, contact_phone=%s,
                    website_url=%s, company_size=%s, founded_year=%s, 
                    company_description=%s, logo_path=%s, updated_at=NOW()
                WHERE employer_id=%s
            """, (company_name, industry, location, phone, website, company_size, 
                  founded_year, description, logo_path, employer_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Update employer error: {e}")
            return False

    # ============ JOBS ============
    def post_job(self, employer_id, title, description, requirements, location,
             salary_min, salary_max, job_type, is_featured, 
             experience_required="", education_required="", category="", skills_required=""):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO jobs (employer_id, title, description, requirements, location,
                    salary_min, salary_max, job_type, is_featured, experience_required, 
                    education_required, category, skills_required)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (employer_id, title, description, requirements, location,
                  salary_min, salary_max, job_type, is_featured, experience_required,
                  education_required, category, skills_required))
            self.conn.commit()
            job_id = cursor.lastrowid
            cursor.close()
            return job_id
        except Exception as e:
            print(f"Post job error: {e}")
            return None

    def get_all_active_jobs(self):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT j.*, e.company_name
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE j.is_active = 1
                ORDER BY j.is_featured DESC, j.posted_date DESC
            """)
            jobs = cursor.fetchall()
            cursor.close()
            return jobs
        except Exception as e:
            print(f"Get jobs error: {e}")
            return []

    def search_jobs(self, keyword):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT j.*, e.company_name
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE j.is_active = 1 AND (j.title LIKE %s OR j.description LIKE %s)
                ORDER BY j.posted_date DESC
            """, (f'%{keyword}%', f'%{keyword}%'))
            jobs = cursor.fetchall()
            cursor.close()
            return jobs
        except Exception as e:
            print(f"Search error: {e}")
            return []

    def search_jobs_with_filters(self, keyword="", location="", industry="", salary_min="", skills=""):
        try:
            cursor = self.conn.cursor()
            query = """
                SELECT j.*, e.company_name, e.industry
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE j.is_active = 1
            """
            params = []

            if keyword:
                query += " AND (j.title LIKE %s OR j.description LIKE %s)"
                params.extend([f'%{keyword}%', f'%{keyword}%'])

            if location:
                query += " AND j.location LIKE %s"
                params.append(f'%{location}%')

            if industry:
                query += " AND e.industry LIKE %s"
                params.append(f'%{industry}%')

            if salary_min:
                query += " AND j.salary_min >= %s"
                params.append(int(salary_min))

            if skills:
                query += " AND (j.requirements LIKE %s OR j.description LIKE %s)"
                params.extend([f'%{skills}%', f'%{skills}%'])

            query += " ORDER BY j.posted_date DESC"

            cursor.execute(query, params)
            jobs = cursor.fetchall()
            cursor.close()
            return jobs
        except Exception as e:
            print(f"Search filters error: {e}")
            return []

    def get_jobs_by_employer(self, employer_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT j.*, COUNT(a.application_id) as total_applications
                FROM jobs j
                LEFT JOIN applications a ON j.job_id = a.job_id
                WHERE j.employer_id = %s
                GROUP BY j.job_id
                ORDER BY j.posted_date DESC
            """, (employer_id,))
            jobs = cursor.fetchall()
            cursor.close()
            return jobs
        except Exception as e:
            print(f"Get employer jobs error: {e}")
            return []

    def update_job(self, job_id, title, description, requirements, location):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                UPDATE jobs SET title=%s, description=%s, requirements=%s, location=%s
                WHERE job_id=%s
            """, (title, description, requirements, location, job_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Update job error: {e}")
            return False

    def close_job(self, job_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("UPDATE jobs SET is_active = 0 WHERE job_id = %s", (job_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Close job error: {e}")
            return False

    def get_job_details(self, job_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT j.*, e.company_name
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE j.job_id = %s
            """, (job_id,))
            job = cursor.fetchone()
            cursor.close()
            return job
        except Exception as e:
            print(f"Get job details error: {e}")
            return None

    # ============ APPLICATIONS ============
    def apply_for_job(self, job_id, seeker_id, cover_letter=""):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM applications WHERE job_id = %s AND seeker_id = %s", (job_id, seeker_id))
            existing = cursor.fetchone()
            if existing:
                cursor.close()
                return False
            
            cursor.execute("""
                INSERT INTO applications (job_id, seeker_id, cover_letter, app_status)
                VALUES (%s, %s, %s, 'Applied')
            """, (job_id, seeker_id, cover_letter))
            self.conn.commit()
            cursor.execute("UPDATE jobs SET applications_count = applications_count + 1 WHERE job_id = %s", (job_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Apply error: {e}")
            return False

    def get_my_applications(self, seeker_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT a.*, j.title, e.company_name, a.app_status as status
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE a.seeker_id = %s
                ORDER BY a.applied_date DESC
            """, (seeker_id,))
            apps = cursor.fetchall()
            cursor.close()
            return apps
        except Exception as e:
            print(f"Get applications error: {e}")
            return []

    def get_applications_for_employer(self, employer_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT a.*, j.title, js.first_name, js.last_name, js.skills, js.resume_path,
                       js.seeker_id, u.email, a.app_status as status
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                JOIN job_seekers js ON a.seeker_id = js.seeker_id
                JOIN users u ON js.user_id = u.user_id
                WHERE j.employer_id = %s
                ORDER BY a.applied_date DESC
            """, (employer_id,))
            apps = cursor.fetchall()
            cursor.close()
            return apps
        except Exception as e:
            print(f"Get employer apps error: {e}")
            return []

    def update_application_status(self, application_id, status):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                UPDATE applications SET app_status = %s, status_updated_at = NOW()
                WHERE application_id = %s
            """, (status, application_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Update status error: {e}")
            return False

    def download_resume(self, application_id, employer_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT js.resume_path, js.first_name, js.last_name
                FROM applications a
                JOIN job_seekers js ON a.seeker_id = js.seeker_id
                JOIN jobs j ON a.job_id = j.job_id
                WHERE a.application_id = %s AND j.employer_id = %s
            """, (application_id, employer_id))
            result = cursor.fetchone()
            cursor.close()
            return result
        except Exception as e:
            print(f"Download resume error: {e}")
            return None

    # ============ SAVED JOBS ============
    def save_job(self, job_id, seeker_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO saved_jobs (job_id, seeker_id) VALUES (%s, %s)", (job_id, seeker_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Save job error: {e}")
            return False

    def get_saved_jobs(self, seeker_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT sj.*, j.title, j.location, j.salary_min, j.salary_max, e.company_name, sj.saved_date
                FROM saved_jobs sj
                JOIN jobs j ON sj.job_id = j.job_id
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE sj.seeker_id = %s
                ORDER BY sj.saved_date DESC
            """, (seeker_id,))
            saved = cursor.fetchall()
            cursor.close()
            return saved
        except Exception as e:
            print(f"Get saved jobs error: {e}")
            return []

    def unsave_job(self, job_id, seeker_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM saved_jobs WHERE job_id = %s AND seeker_id = %s", (job_id, seeker_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Unsave job error: {e}")
            return False

    # ============ INTERVIEWS ============
    def schedule_interview(self, application_id, scheduled_date, scheduled_time, duration_minutes,
                          interview_type, meeting_link, location, interviewer_name, notes=""):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO interviews (application_id, scheduled_date, scheduled_time, duration_minutes,
                    interview_type, meeting_link, interview_location, interviewer_name, notes, interview_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'Scheduled')
            """, (application_id, scheduled_date, scheduled_time, duration_minutes,
                  interview_type, meeting_link, location, interviewer_name, notes))
            self.conn.commit()
            interview_id = cursor.lastrowid
            cursor.close()
            return interview_id
        except Exception as e:
            print(f"Schedule interview error: {e}")
            return None

    def get_interviews_for_employer(self, employer_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT i.*, a.application_id, j.title, js.first_name, js.last_name, js.email, js.phone
                FROM interviews i
                JOIN applications a ON i.application_id = a.application_id
                JOIN jobs j ON a.job_id = j.job_id
                JOIN job_seekers js ON a.seeker_id = js.seeker_id
                WHERE j.employer_id = %s
                ORDER BY i.scheduled_date DESC
            """, (employer_id,))
            interviews = cursor.fetchall()
            cursor.close()
            return interviews
        except Exception as e:
            print(f"Get employer interviews error: {e}")
            return []

    def get_interviews_for_seeker(self, seeker_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT i.*, a.application_id, j.title, e.company_name
                FROM interviews i
                JOIN applications a ON i.application_id = a.application_id
                JOIN jobs j ON a.job_id = j.job_id
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE a.seeker_id = %s
                ORDER BY i.scheduled_date DESC
            """, (seeker_id,))
            interviews = cursor.fetchall()
            cursor.close()
            return interviews
        except Exception as e:
            print(f"Get seeker interviews error: {e}")
            return []

    def update_interview_status(self, interview_id, status, feedback=None, result=None):
        try:
            cursor = self.conn.cursor()
            if feedback:
                cursor.execute("""
                    UPDATE interviews SET interview_status=%s, feedback=%s, result=%s
                    WHERE interview_id=%s
                """, (status, feedback, result, interview_id))
            else:
                cursor.execute("""
                    UPDATE interviews SET interview_status=%s, result=%s
                    WHERE interview_id=%s
                """, (status, result, interview_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Update interview error: {e}")
            return False

    # ============ RATINGS ============
    def add_rating(self, from_user_id, to_user_id, rating_value, review_text, category, application_id=None):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO ratings (from_user_id, to_user_id, rating_value, review_text, rating_type, application_id)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (from_user_id, to_user_id, rating_value, review_text, category, application_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Add rating error: {e}")
            return False

    def get_user_rating(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT AVG(rating_value) as avg_rating FROM ratings WHERE to_user_id = %s", (user_id,))
            result = cursor.fetchone()
            cursor.close()
            return result['avg_rating'] if result and result['avg_rating'] else 0
        except Exception as e:
            print(f"Get rating error: {e}")
            return 0

    # ============ MESSAGES ============
    def send_message(self, sender_id, receiver_id, message):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO messages (sender_id, receiver_id, message_text)
                VALUES (%s, %s, %s)
            """, (sender_id, receiver_id, message))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Send message error: {e}")
            return False

    def get_conversations(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT DISTINCT 
                    CASE 
                        WHEN m.sender_id = %s THEN m.receiver_id
                        ELSE m.sender_id
                    END as other_user_id
                FROM messages m
                WHERE m.sender_id = %s OR m.receiver_id = %s
            """, (user_id, user_id, user_id))
            
            other_users = cursor.fetchall()
            cursor.close()
            
            conversations = []
            for other in other_users:
                other_id = other['other_user_id']
                
                # Get user name
                cursor2 = self.conn.cursor()
                cursor2.execute("SELECT name FROM users WHERE user_id = %s", (other_id,))
                user_result = cursor2.fetchone()
                cursor2.close()
                
                # Get last message
                cursor3 = self.conn.cursor()
                cursor3.execute("""
                    SELECT message_text FROM messages 
                    WHERE (sender_id = %s AND receiver_id = %s) 
                       OR (sender_id = %s AND receiver_id = %s)
                    ORDER BY sent_at DESC LIMIT 1
                """, (user_id, other_id, other_id, user_id))
                msg_result = cursor3.fetchone()
                cursor3.close()
                
                conversations.append({
                    'other_user_id': other_id,
                    'other_user_name': user_result['name'] if user_result else 'Unknown User',
                    'last_message': msg_result['message_text'][:50] + '...' if msg_result and len(msg_result['message_text']) > 50 else (msg_result['message_text'] if msg_result else 'No messages')
                })
            
            return conversations
        except Exception as e:
            print(f"Get conversations error: {e}")
            return []

    def get_messages_between(self, user1_id, user2_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT m.*, u.name as sender_name
                FROM messages m
                JOIN users u ON m.sender_id = u.user_id
                WHERE (m.sender_id = %s AND m.receiver_id = %s)
                   OR (m.sender_id = %s AND m.receiver_id = %s)
                ORDER BY m.sent_at ASC
            """, (user1_id, user2_id, user2_id, user1_id))
            messages = cursor.fetchall()
            cursor.close()
            return messages
        except Exception as e:
            print(f"Get messages error: {e}")
            return []

    def get_all_users_for_messaging(self, current_user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT user_id, name, email, role
                FROM users
                WHERE user_id != %s AND is_active = 1
                ORDER BY name
            """, (current_user_id,))
            users = cursor.fetchall()
            cursor.close()
            return users
        except Exception as e:
            print(f"Get users error: {e}")
            return []

    # ============ NOTIFICATIONS ============
    def create_notification(self, user_id, title, message, notif_type, related_id=None):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO notifications (user_id, title, message_text, notification_type, related_id)
                VALUES (%s, %s, %s, %s, %s)
            """, (user_id, title, message, notif_type, related_id))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Create notification error: {e}")
            return False

    def get_notifications(self, user_id, unread_only=False):
        try:
            cursor = self.conn.cursor()
            if unread_only:
                cursor.execute("""
                    SELECT * FROM notifications 
                    WHERE user_id = %s AND is_read = FALSE 
                    ORDER BY created_at DESC
                """, (user_id,))
            else:
                cursor.execute("""
                    SELECT * FROM notifications 
                    WHERE user_id = %s 
                    ORDER BY created_at DESC LIMIT 50
                """, (user_id,))
            notifications = cursor.fetchall()
            cursor.close()
            return notifications
        except Exception as e:
            print(f"Get notifications error: {e}")
            return []

    def mark_notification_read(self, notification_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("UPDATE notifications SET is_read = TRUE WHERE notification_id = %s", (notification_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Mark read error: {e}")
            return False

    # ============ ADMIN ============
    def get_all_users(self):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT user_id, email, name, role, created_at, last_login FROM users ORDER BY created_at DESC")
            users = cursor.fetchall()
            cursor.close()
            return users
        except Exception as e:
            print(f"Get users error: {e}")
            return []

    def get_all_jobs_admin(self):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT j.*, e.company_name,
                       (SELECT COUNT(*) FROM applications WHERE job_id = j.job_id) as total_apps
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                ORDER BY j.posted_date DESC
            """)
            jobs = cursor.fetchall()
            cursor.close()
            return jobs
        except Exception as e:
            print(f"Get jobs error: {e}")
            return []

    def get_statistics(self):
        try:
            cursor = self.conn.cursor()
            stats = {}
            cursor.execute("SELECT COUNT(*) as count FROM users")
            stats['users'] = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM jobs WHERE is_active=1")
            stats['jobs'] = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM applications")
            stats['applications'] = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM employers WHERE is_verified=1")
            stats['verified_employers'] = cursor.fetchone()['count']
            cursor.close()
            return stats
        except Exception as e:
            print(f"Get stats error: {e}")
            return {'users': 0, 'jobs': 0, 'applications': 0, 'verified_employers': 0}

    def delete_user(self, user_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Delete user error: {e}")
            return False

    def delete_job(self, job_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM jobs WHERE job_id = %s", (job_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Delete job error: {e}")
            return False

    def verify_employer(self, employer_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("UPDATE employers SET is_verified = TRUE WHERE employer_id = %s", (employer_id,))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Verify employer error: {e}")
            return False

    # ============ RECOMMENDATIONS ============
    def get_recommended_jobs(self, seeker_id):
        """Get personalized job recommendations based on skills, experience, and location"""
        try:
            cursor = self.conn.cursor()
        
        # Get complete seeker profile
            cursor.execute("""
                SELECT skills, experience_years, city, education, certifications 
                FROM job_seekers 
                WHERE seeker_id = %s
            """, (seeker_id,))
            seeker = cursor.fetchone()
        
            if not seeker or not seeker.get('skills'):
            # No profile or no skills - return featured jobs
                cursor.execute("""
                    SELECT j.*, e.company_name, e.industry,
                       (SELECT COUNT(*) FROM applications WHERE job_id = j.job_id) as total_apps
                    FROM jobs j
                    JOIN employers e ON j.employer_id = e.employer_id
                    WHERE j.is_active = 1
                    ORDER BY j.is_featured DESC, j.posted_date DESC
                    LIMIT 8
                """)
                jobs = cursor.fetchall()
                cursor.close()
                return jobs
        
        # Parse seeker skills (convert to list for easier matching)
            seeker_skills_raw = seeker['skills'].lower()
        # Extract individual skills (comma, space, or newline separated)
            import re
            seeker_skills = []
        # Split by common delimiters
            for part in re.split(r'[,;\n]', seeker_skills_raw):
                for skill in part.strip().split():
                    skill_clean = skill.strip().strip(',').strip('.').lower()
                    if len(skill_clean) > 1 and skill_clean not in seeker_skills:
                        seeker_skills.append(skill_clean)
        
            seeker_exp = float(seeker.get('experience_years', 0))
            seeker_city = (seeker.get('city') or '').lower()
        
        # Get all active jobs
            cursor.execute("""
                SELECT j.*, e.company_name, e.industry
                FROM jobs j
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE j.is_active = 1
            """)
            all_jobs = cursor.fetchall()
            cursor.close()
        
        # Score each job
            scored_jobs = []
        
            for job in all_jobs:
                score = 0
                match_details = []
            
            # Get job text for matching (title, description, requirements, skills)
                job_title = (job.get('title') or '').lower()
                job_desc = (job.get('description') or '').lower()
                job_req = (job.get('requirements') or '').lower()
                job_skills = (job.get('skills_required') or '').lower()
                job_industry = (job.get('industry') or '').lower()
            
            # Combine all job text
                all_job_text = f"{job_title} {job_desc} {job_req} {job_skills} {job_industry}"
            
            # 1. SKILLS MATCHING (60 points max) - MOST IMPORTANT
                skills_found = []
                for skill in seeker_skills:
                    if len(skill) > 1:  # Ignore single characters
                        if skill in all_job_text:
                            skills_found.append(skill)
            
                if seeker_skills:
                    skill_match_ratio = len(skills_found) / len(seeker_skills)
                    skill_score = min(60, skill_match_ratio * 60)
                    score += skill_score
                
                # Bonus for exact title match
                    if any(skill in job_title for skill in seeker_skills[:3]):
                        score += 10
            
            # 2. EXPERIENCE MATCHING (20 points max)
                exp_required = job.get('experience_required', '')
                if exp_required:
                    exp_numbers = re.findall(r'\d+', str(exp_required))
                    if exp_numbers:
                        required_exp = float(exp_numbers[0])
                        if seeker_exp >= required_exp:
                            exp_bonus = 20 if seeker_exp >= required_exp + 2 else 15
                            score += exp_bonus
                        elif seeker_exp >= required_exp - 1:
                            score += 8  # Close enough
                        else:
                            score += 3  # Underqualified but still something
                    else:
                        score += 10
                else:
                    score += 12  # No experience requirement
            
            # 3. LOCATION MATCHING (15 points max)
                job_location = (job.get('location') or '').lower()
                if seeker_city and seeker_city in job_location:
                    score += 15
                elif 'remote' in job_location:
                    score += 12  # Remote work is good
                elif seeker_city:
                # Check if same state or region
                    seeker_state = seeker_city.split(',')[-1].strip() if ',' in seeker_city else seeker_city
                    if seeker_state and len(seeker_state) > 2 and seeker_state in job_location:
                        score += 8
            
            # 4. JOB TYPE PREFERENCE (5 points)
                job_type = job.get('job_type', '').lower()
                if 'remote' in job_type and seeker_city:
                    score += 5
                elif 'full-time' in job_type:
                    score += 3
            
            # 5. FEATURED JOBS BOOST (5 points)
                    if job.get('is_featured'):
                     score += 5
            
            # Only include jobs with reasonable match (score >= 20)
                if score >= 20:
                    job['_score'] = min(100, int(score))
                    job['_matched_skills'] = skills_found[:5]  # Store matched skills for display
                    scored_jobs.append(job)
        
        # Sort by score (highest first)
            scored_jobs.sort(key=lambda x: x.get('_score', 0), reverse=True)
        
        # Return top 12 recommendations
            return scored_jobs[:12]
        
        except Exception as e:
            print(f"Get recommendations error: {e}")
            import traceback
            traceback.print_exc()
            return []

    # ============ ANALYTICS ============
    def get_employer_analytics(self, employer_id):
        try:
            cursor = self.conn.cursor()
            analytics = {}
        
            # Total jobs
            cursor.execute("SELECT COUNT(*) as total FROM jobs WHERE employer_id = %s", (employer_id,))
            result = cursor.fetchone()
            analytics['total_jobs'] = result['total'] if result else 0
        
            # Total applications
            cursor.execute("""
                SELECT COUNT(*) as total FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                WHERE j.employer_id = %s
            """, (employer_id,))
            result = cursor.fetchone()
            analytics['total_applications'] = result['total'] if result else 0
        
            # Applications by status
            cursor.execute("""
                SELECT a.app_status as status, COUNT(*) as count
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                WHERE j.employer_id = %s
                GROUP BY a.app_status
            """, (employer_id,))
            analytics['applications_by_status'] = cursor.fetchall()
        
            # Monthly job views - handle if table doesn't exist
            try:
                cursor.execute("""
                    SELECT DATE_FORMAT(jv.viewed_at, '%%Y-%%m') as month, COUNT(*) as views
                    FROM job_views jv
                    JOIN jobs j ON jv.job_id = j.job_id
                    WHERE j.employer_id = %s AND jv.viewed_at >= DATE_SUB(NOW(), INTERVAL 6 MONTH)
                    GROUP BY DATE_FORMAT(jv.viewed_at, '%%Y-%%m')
                    ORDER BY month DESC
                """, (employer_id,))
                analytics['monthly_views'] = cursor.fetchall()
            except:
                analytics['monthly_views'] = []
        
            # Average response time
            cursor.execute("""
                SELECT AVG(TIMESTAMPDIFF(HOUR, applied_date, status_updated_at)) as avg_response_hours
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                WHERE j.employer_id = %s AND a.app_status != 'Applied'
            """, (employer_id,))
            result = cursor.fetchone()
            analytics['avg_response_hours'] = result['avg_response_hours'] if result and result['avg_response_hours'] else 0
        
            # Top performing jobs
            cursor.execute("""
                SELECT j.title, COUNT(a.application_id) as applications, j.views_count
                FROM jobs j
                LEFT JOIN applications a ON j.job_id = a.job_id
                WHERE j.employer_id = %s
                GROUP BY j.job_id
                ORDER BY applications DESC
                LIMIT 5
            """, (employer_id,))
            analytics['top_jobs'] = cursor.fetchall()
        
            cursor.close()
            return analytics
        except Exception as e:
            print(f"Get analytics error: {e}")
            return {
                'total_jobs': 0,
                'total_applications': 0,
                'applications_by_status': [],
                'monthly_views': [],
                'avg_response_hours': 0,
                'top_jobs': []
            }

    def close(self):
        if self.conn:
            self.conn.close()

    def create_backup_record(self, filename, size, backup_type='full', created_by=None):
        """Create backup record in database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO backup_records (backup_filename, backup_size, backup_type, created_by, created_at)
                VALUES (%s, %s, %s, %s, NOW())
            """, (filename, size, backup_type, created_by))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Create backup record error: {e}")
        return False

    def get_backup_records(self):
        """Get all backup records"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM backup_records ORDER BY created_at DESC")
            records = cursor.fetchall()
            cursor.close()
            return records
        except Exception as e:
            print(f"Get backup records error: {e}")
        return []       
    def export_user_data(self, user_id):
        """GDPR Right to Access - Export all user data"""
        try:
            cursor = self.conn.cursor()
            data = {}
        
        # User info
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            data['user'] = cursor.fetchone()
        
        # Seeker profile
            cursor.execute("SELECT * FROM job_seekers WHERE user_id = %s", (user_id,))
            data['seeker_profile'] = cursor.fetchone()
        
        # Employer profile
            cursor.execute("SELECT * FROM employers WHERE user_id = %s", (user_id,))
            data['employer_profile'] = cursor.fetchone()
        
        # Applications
            cursor.execute("""
                SELECT a.*, j.title, e.company_name 
                FROM applications a
                JOIN jobs j ON a.job_id = j.job_id
                JOIN employers e ON j.employer_id = e.employer_id
                WHERE a.seeker_id = (SELECT seeker_id FROM job_seekers WHERE user_id = %s)
            """, (user_id,))
            data['applications'] = cursor.fetchall()
        
        # Jobs posted (if employer)
            cursor.execute("""
                SELECT j.*, COUNT(a.application_id) as total_applications
                FROM jobs j
                LEFT JOIN applications a ON j.job_id = a.job_id
                WHERE j.employer_id = (SELECT employer_id FROM employers WHERE user_id = %s)
                GROUP BY j.job_id
            """, (user_id,))
            data['jobs_posted'] = cursor.fetchall()
        
        # Messages
            cursor.execute("""
                SELECT * FROM messages 
                WHERE sender_id = %s OR receiver_id = %s
            """, (user_id, user_id))
            data['messages'] = cursor.fetchall()
        
        # Notifications
            cursor.execute("SELECT * FROM notifications WHERE user_id = %s", (user_id,))
            data['notifications'] = cursor.fetchall()
        
        # Ratings given
            cursor.execute("SELECT * FROM ratings WHERE from_user_id = %s", (user_id,))
            data['ratings_given'] = cursor.fetchall()
        
        # Ratings received
            cursor.execute("SELECT * FROM ratings WHERE to_user_id = %s", (user_id,))
            data['ratings_received'] = cursor.fetchall()
        
        # Interviews
            cursor.execute("""
                SELECT i.*, j.title
                FROM interviews i
                JOIN applications a ON i.application_id = a.application_id
                JOIN jobs j ON a.job_id = j.job_id
                WHERE a.seeker_id = (SELECT seeker_id FROM job_seekers WHERE user_id = %s)
            """, (user_id,))
            data['interviews'] = cursor.fetchall()
        
            cursor.close()
            return data
        except Exception as e:
            print(f"Export error: {e}")
            return None

    def anonymize_user_data(self, user_id):
        """GDPR Right to be Forgotten - Anonymize user data"""
        try:
            cursor = self.conn.cursor()
        
        # Anonymize user
            cursor.execute("""
                UPDATE users 
                SET email = CONCAT('deleted_', user_id, '@deleted.com'),
                    name = 'Deleted User',
                    password = 'ANONYMIZED',
                    is_active = 0,
                    data_consent_given = FALSE
                WHERE user_id = %s
            """, (user_id,))
        
        # Anonymize job seeker profile
            cursor.execute("""
                UPDATE job_seekers 
                SET first_name = 'Deleted',
                    last_name = 'User',
                    phone = NULL,
                    city = NULL,
                    skills = NULL,
                    education = NULL,
                    certifications = NULL,
                    resume_path = NULL,
                    linkedin_url = NULL,
                    github_url = NULL,
                    portfolio_url = NULL,
                    email = CONCAT('deleted_', seeker_id, '@deleted.com')
                WHERE user_id = %s
            """, (user_id,))
        
        # Anonymize employer profile
            cursor.execute("""
                UPDATE employers 
                SET company_name = CONCAT('Deleted Company_', employer_id),
                    industry = NULL,
                    location = NULL,
                    contact_phone = NULL,
                    company_description = NULL,
                    logo_path = NULL,
                    website_url = NULL,
                    twitter_url = NULL,
                    linkedin_url = NULL,
                    facebook_url = NULL,
                    email = CONCAT('deleted_', employer_id, '@deleted.com')
                WHERE user_id = %s
            """, (user_id,))
        
            self.conn.commit()
            cursor.close()
        
        # Log the action
            self.log_audit(user_id, 'GDPR_ANONYMIZE', 'users', user_id, None, 'User data anonymized for GDPR compliance')
        
            return True
        except Exception as e:
            print(f"Anonymize error: {e}")
            return False

    def create_backup_record(self, filename, size, backup_type='full', created_by=None):
        """Create backup record in database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO backup_records (backup_filename, backup_size, backup_type, created_by, created_at)
                VALUES (%s, %s, %s, %s, NOW())
            """, (filename, size, backup_type, created_by))
            self.conn.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Create backup record error: {e}")
            return False

    def get_backup_records(self):
        """Get all backup records"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM backup_records ORDER BY created_at DESC")
            records = cursor.fetchall()
            cursor.close()
            return records
        except Exception as e:
            print(f"Get backup records error: {e}")
            return []