import pymysql
import hashlib

def setup_database():
    print("=" * 60)
    print("JOB PORTAL SYSTEM - DATABASE SETUP")
    print("=" * 60)
    
    try:
        # Connect to MySQL server
        conn = pymysql.connect(
            host='localhost',
            user='root',
            password='sania123',
            charset='utf8mb4'
        )
        cursor = conn.cursor()
        
        # Drop and create database
        print("\n📁 Creating database...")
        cursor.execute("DROP DATABASE IF EXISTS jobportal_system")
        cursor.execute("CREATE DATABASE jobportal_system")
        cursor.execute("USE jobportal_system")
        print("   ✅ Database created")
        
        # Create Users Table
        print("\n📋 Creating tables...")
        cursor.execute("""
            CREATE TABLE users (
                user_id INT PRIMARY KEY AUTO_INCREMENT,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                name VARCHAR(100) NOT NULL,
                role VARCHAR(20) NOT NULL,
                is_active BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP NULL
            )
        """)
        print("   ✅ users table")
        
        # Create Job Seekers Table
        cursor.execute("""
            CREATE TABLE job_seekers (
                seeker_id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                phone VARCHAR(20),
                city VARCHAR(100),
                skills TEXT,
                experience_years DECIMAL(3,1) DEFAULT 0,
                education TEXT,
                certifications TEXT,
                resume_path VARCHAR(500),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ job_seekers table")
        
        # Create Employers Table
        cursor.execute("""
            CREATE TABLE employers (
                employer_id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                company_name VARCHAR(200) NOT NULL,
                industry VARCHAR(100),
                location VARCHAR(200),
                contact_phone VARCHAR(20),
                company_description TEXT,
                logo_path VARCHAR(500),
                is_verified BOOLEAN DEFAULT FALSE,
                total_jobs_posted INT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ employers table")
        
        # Create Jobs Table
        cursor.execute("""
            CREATE TABLE jobs (
                job_id INT PRIMARY KEY AUTO_INCREMENT,
                employer_id INT NOT NULL,
                title VARCHAR(200) NOT NULL,
                description TEXT NOT NULL,
                requirements TEXT NOT NULL,
                location VARCHAR(200),
                salary_min INT,
                salary_max INT,
                job_type VARCHAR(50) DEFAULT 'Full-time',
                is_featured BOOLEAN DEFAULT FALSE,
                is_active BOOLEAN DEFAULT TRUE,
                views_count INT DEFAULT 0,
                applications_count INT DEFAULT 0,
                posted_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (employer_id) REFERENCES employers(employer_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ jobs table")
        
        # Create Applications Table
        cursor.execute("""
            CREATE TABLE applications (
                application_id INT PRIMARY KEY AUTO_INCREMENT,
                job_id INT NOT NULL,
                seeker_id INT NOT NULL,
                cover_letter TEXT,
                app_status VARCHAR(50) DEFAULT 'Applied',
                status_updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (job_id) REFERENCES jobs(job_id) ON DELETE CASCADE,
                FOREIGN KEY (seeker_id) REFERENCES job_seekers(seeker_id) ON DELETE CASCADE,
                UNIQUE KEY unique_application (job_id, seeker_id)
            )
        """)
        print("   ✅ applications table")
        
        # Create Interviews Table
        cursor.execute("""
            CREATE TABLE interviews (
                interview_id INT PRIMARY KEY AUTO_INCREMENT,
                application_id INT NOT NULL,
                scheduled_date DATE NOT NULL,
                scheduled_time TIME NOT NULL,
                duration_minutes INT DEFAULT 60,
                interview_type VARCHAR(50) DEFAULT 'Online',
                meeting_link VARCHAR(500),
                interview_location VARCHAR(300),
                interview_status VARCHAR(50) DEFAULT 'Scheduled',
                notes TEXT,
                interviewer_name VARCHAR(100),
                feedback TEXT,
                result VARCHAR(50) DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (application_id) REFERENCES applications(application_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ interviews table")
        
        # Create Saved Jobs Table
        cursor.execute("""
            CREATE TABLE saved_jobs (
                saved_id INT PRIMARY KEY AUTO_INCREMENT,
                job_id INT NOT NULL,
                seeker_id INT NOT NULL,
                saved_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (job_id) REFERENCES jobs(job_id) ON DELETE CASCADE,
                FOREIGN KEY (seeker_id) REFERENCES job_seekers(seeker_id) ON DELETE CASCADE,
                UNIQUE KEY unique_saved (job_id, seeker_id)
            )
        """)
        print("   ✅ saved_jobs table")
        
        # Create Messages Table
        cursor.execute("""
            CREATE TABLE messages (
                message_id INT PRIMARY KEY AUTO_INCREMENT,
                sender_id INT NOT NULL,
                receiver_id INT NOT NULL,
                message_text TEXT NOT NULL,
                is_read BOOLEAN DEFAULT FALSE,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (sender_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (receiver_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ messages table")
        
        # Create Ratings Table
        cursor.execute("""
            CREATE TABLE ratings (
                rating_id INT PRIMARY KEY AUTO_INCREMENT,
                from_user_id INT NOT NULL,
                to_user_id INT NOT NULL,
                application_id INT,
                rating_value INT NOT NULL,
                review_text TEXT,
                rating_type VARCHAR(50) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (from_user_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (to_user_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (application_id) REFERENCES applications(application_id) ON DELETE SET NULL
            )
        """)
        print("   ✅ ratings table")
        
        # Create Notifications Table
        cursor.execute("""
            CREATE TABLE notifications (
                notification_id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                title VARCHAR(200) NOT NULL,
                message_text TEXT NOT NULL,
                notification_type VARCHAR(50) DEFAULT 'system',
                is_read BOOLEAN DEFAULT FALSE,
                related_id INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            )
        """)
        print("   ✅ notifications table")
        
        # Insert Default Admin
        print("\n👤 Inserting default users...")
        admin_password = hashlib.sha256("admin123".encode()).hexdigest()
        cursor.execute("""
            INSERT INTO users (email, password, name, role) 
            VALUES (%s, %s, %s, %s)
        """, ('admin@jobportal.com', admin_password, 'System Administrator', 'admin'))
        print("   ✅ Admin user created")
        
        # Insert Sample Job Seeker
        seeker_password = hashlib.sha256("seeker123".encode()).hexdigest()
        cursor.execute("""
            INSERT INTO users (email, password, name, role) 
            VALUES (%s, %s, %s, %s)
        """, ('seeker@email.com', seeker_password, 'John Smith', 'seeker'))
        seeker_user_id = cursor.lastrowid
        cursor.execute("""
            INSERT INTO job_seekers (user_id, first_name, last_name, phone, city, skills, experience_years, education) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (seeker_user_id, 'John', 'Smith', '+1 555-123-4567', 'New York', 'Python, SQL, JavaScript, React', 3, 'Bachelor of Science in Computer Science'))
        print("   ✅ Job Seeker created (seeker@email.com / seeker123)")
        
        # Insert Sample Employer
        employer_password = hashlib.sha256("employer123".encode()).hexdigest()
        cursor.execute("""
            INSERT INTO users (email, password, name, role) 
            VALUES (%s, %s, %s, %s)
        """, ('employer@tech.com', employer_password, 'Tech Corp', 'employer'))
        employer_user_id = cursor.lastrowid
        cursor.execute("""
            INSERT INTO employers (user_id, company_name, industry, location, contact_phone, company_description, is_verified) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (employer_user_id, 'Tech Corp Solutions', 'Information Technology', 'San Francisco, CA', '+1 555-555-5555', 'Leading technology company specializing in innovative software solutions', True))
        employer_id = cursor.lastrowid
        print("   ✅ Employer created (employer@tech.com / employer123)")
        
        # Insert Sample Recruiter
        recruiter_password = hashlib.sha256("recruiter123".encode()).hexdigest()
        cursor.execute("""
            INSERT INTO users (email, password, name, role) 
            VALUES (%s, %s, %s, %s)
        """, ('recruiter@hr.com', recruiter_password, 'Sarah Johnson', 'recruiter'))
        recruiter_user_id = cursor.lastrowid
        cursor.execute("""
            INSERT INTO employers (user_id, company_name, industry, location, contact_phone, company_description, is_verified) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (recruiter_user_id, 'Global HR Solutions', 'Human Resources', 'Chicago, IL', '+1 555-777-8888', 'Professional recruitment and HR consulting firm', True))
        print("   ✅ Recruiter created (recruiter@hr.com / recruiter123)")
        
        # Insert Sample Jobs
        print("\n💼 Inserting sample jobs...")
        cursor.execute("""
            INSERT INTO jobs (employer_id, title, description, requirements, location, salary_min, salary_max, job_type, is_featured, is_active) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (employer_id, 'Senior Software Engineer', 
              'We are looking for an experienced software engineer to join our dynamic team. You will be responsible for designing and developing scalable web applications.',
              '5+ years of experience with Python/Django, strong problem-solving skills, experience with cloud platforms (AWS/GCP)',
              'San Francisco, CA', 120000, 180000, 'Full-time', True, True))
        
        cursor.execute("""
            INSERT INTO jobs (employer_id, title, description, requirements, location, salary_min, salary_max, job_type, is_active) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (employer_id, 'Frontend Developer', 
              'Join our frontend team to build beautiful and responsive user interfaces.',
              '3+ years experience with React, HTML5, CSS3, JavaScript, understanding of modern frontend architecture',
              'Remote', 80000, 120000, 'Remote', True))
        
        cursor.execute("""
            INSERT INTO jobs (employer_id, title, description, requirements, location, salary_min, salary_max, job_type, is_active) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (employer_id, 'DevOps Engineer', 
              'Looking for a DevOps engineer to manage our cloud infrastructure and CI/CD pipelines.',
              'Experience with Docker, Kubernetes, Jenkins, AWS/Azure, infrastructure as code (Terraform)',
              'San Francisco, CA', 110000, 160000, 'Full-time', True))
        print("   ✅ 3 sample jobs created")
        
        # Commit all changes
        conn.commit()
        cursor.close()
        conn.close()
        
        print("\n" + "=" * 60)
        print("✅ DATABASE SETUP COMPLETE!")
        print("=" * 60)
        print("\n📋 LOGIN CREDENTIALS:")
        print("   ┌─────────────────┬────────────────────────────┬─────────────────┐")
        print("   │ Role            │ Email                      │ Password        │")
        print("   ├─────────────────┼────────────────────────────┼─────────────────┤")
        print("   │ Admin           │ admin@jobportal.com        │ admin123        │")
        print("   │ Employer        │ employer@tech.com          │ employer123     │")
        print("   │ Recruiter       │ recruiter@hr.com           │ recruiter123    │")
        print("   │ Job Seeker      │ seeker@email.com           │ seeker123       │")
        print("   └─────────────────┴────────────────────────────┴─────────────────┘")
        print("\n🚀 You can now run: python main.py")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\n💡 Troubleshooting Tips:")
        print("   1. Make sure MySQL is running (Start XAMPP/WAMP)")
        print("   2. Check your MySQL password in db_config.py")
        print("   3. Make sure no other application is using the database")

if __name__ == "__main__":
    setup_database()