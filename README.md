# first-job-portal-application

📌 Table of Contents
Project Overview

Key Features

Who Can Use This System

Technical Requirements

Installation Guide

How to Run the Application

First Time Login

Quick Start Guide

System Screenshots

Folder Structure

Common Issues & Solutions

Frequently Asked Questions

Contact & Support

Project Overview
Job Portal Management System is a complete desktop application that helps connect Job Seekers with Employers and Recruiters. Think of it as a job platform similar to LinkedIn or Indeed, but running directly on your computer.

What Does This System Do?
For Job Seekers: Search for jobs, submit applications, track your application status, and communicate with employers

For Employers: Post job vacancies, review candidate applications, schedule interviews, and hire the best talent

For Recruiters: Manage job postings for companies, review candidates, and coordinate hiring

For Admins: Manage all users, verify companies, and maintain the system

Why Use This System?
Problem	Solution
Manual job applications get lost	All applications are stored in database
No way to track application status	Real-time status updates
Difficult to find suitable candidates	Advanced search and filter options
No centralized communication	Built-in messaging system
No data backup	Automated backup feature
Key Features
🔐 Login & Security
Secure login with email and password

Four user roles: Job Seeker, Employer, Recruiter, Admin

Password encryption using SHA-256 hashing

Account lockout after multiple failed attempts

👨‍💼 For Job Seekers
Create complete professional profile

Upload resume in PDF or Word format

Search jobs by title, company, location, skills, or salary

Filter jobs by job type (Full-time, Part-time, Remote, etc.)

Apply for jobs with one click

Save interesting jobs for later

Track application status (Applied → Shortlisted → Interview → Hired)

Get AI-based job recommendations based on your skills

Send and receive messages from employers

🏢 For Employers
Create and manage company profile

Post job vacancies with detailed descriptions

Set salary ranges and job requirements

Review all applications received

Filter candidates by skills, experience, or certifications

Download candidate resumes

Schedule interviews with candidates

Rate candidates (1-5 stars)

Update application status

Track all interviews (Scheduled, Completed, Cancelled)

👔 For Recruiters
All features similar to Employers

Work on behalf of assigned companies

View company information

Post jobs for the company you represent

Manage applications and interviews

Communicate with candidates

👑 For Admins
View complete system statistics

Manage all users (add, edit, delete)

Verify or unverify employers/recruiters

View all jobs and applications

Delete inappropriate jobs or users

Create database backups

Restore system from backups

Export user data (GDPR compliance)

Anonymize user data for privacy

💬 Messaging System
Direct messaging between job seekers and employers

Real-time conversation history

Unread message notifications

💾 Backup & Security
One-click database backup

Restore system from any backup file

GDPR compliant data export and anonymization

Who Can Use This System
Role	Description	Typical Users
Job Seeker	Looking for job opportunities	Fresh graduates, experienced professionals, anyone seeking employment
Employer	Company owners hiring employees	Business owners, HR managers, company representatives
Recruiter	Hiring on behalf of companies	Recruitment agencies, headhunters, HR consultants
Admin	System manager	IT administrators, system owners
Technical Requirements
Minimum Hardware Requirements
Component	Requirement
Processor	Intel Core i3 or AMD Ryzen 3 (1.6 GHz or higher)
RAM	4 GB DDR4
Storage	10 GB free disk space
Display	1366 × 768 resolution
Network	Required only for remote database access
Recommended Hardware Requirements
Component	Requirement
Processor	Intel Core i5/i7 or AMD Ryzen 5 (2.4 GHz or higher)
RAM	8 GB or 16 GB DDR4
Storage	256 GB SSD
Display	1920 × 1080 Full HD
Software Requirements
Software	Version	Download Link
Windows OS	Windows 10/11 (64-bit)	https://www.microsoft.com
Python	3.12 or higher	https://www.python.org/downloads
MySQL	8.0 or higher	https://www.mysql.com/downloads
MySQL Workbench	Latest (optional)	https://www.mysql.com/products/workbench
Installation Guide
Step 1: Install Python
Go to https://www.python.org/downloads

Download Python 3.12 or higher for Windows

Run the installer

IMPORTANT: Check the box "Add Python to PATH" at the bottom

Click "Install Now"

Wait for installation to complete

Click "Close"

Verify Python installation:

Open Command Prompt (Press Windows key + R, type cmd, press Enter)

Type python --version

You should see: Python 3.12.x

Step 2: Install Required Python Libraries
Open Command Prompt and type the following commands one by one:

bash
pip install PyQt5
pip install PyMySQL
Verify installation:

bash
pip list
You should see PyQt5 and PyMySQL in the list.

Step 3: Install MySQL Database
Go to https://www.mysql.com/downloads

Download MySQL Installer for Windows

Run the installer

Choose "Developer Default" setup type

Follow the installation wizard

Set a root password when prompted (remember this password!)

Complete the installation

Step 4: Create the Database
Open MySQL Command Line Client or MySQL Workbench

Login with your root password

Run the following commands:

sql
CREATE DATABASE job_portal_db;
USE job_portal_db;
Run the SQL script provided with the application to create all tables

Step 5: Configure Database Connection
Open the db_config.py file in the application folder and update the database settings:

python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password_here',  # Change this to your MySQL password
    'database': 'job_portal_db',
    'port': 3306
}
Step 6: Create Required Folders
The application needs these folders to work properly:

Navigate to the application folder

Create the following folders:

uploads/resumes/ (for storing uploaded resume files)

backups/ (for storing database backups)

logs/ (for storing application logs - optional)

How to Run the Application
Method 1: Using Command Prompt
Open Command Prompt (Press Windows key + R, type cmd, press Enter)

Navigate to the application folder:

bash
cd C:\Users\Sania\Desktop\job_portal
Run the main application:

bash
python main.py
Method 2: Double-Click
Simply double-click the main.py file (if Python is associated with .py files)

Method 3: Create a Batch File (Easy Launch)
Create a new file named run_app.bat in the application folder with this content:

batch
@echo off
cd /d C:\Users\Sania\Desktop\job_portal
python main.py
pause
Double-click run_app.bat to launch the application anytime.

First Time Login
Default Admin Account
Field	Value
Account Type	Admin
Email	admin@example.com
Password	admin123
⚠️ IMPORTANT: Change the admin password after first login for security!

Creating a Job Seeker Account
On the login screen, click "CREATE NEW ACCOUNT"

Fill in your details:

Full Name

Email Address (must be unique)

Password (minimum 6 characters)

Confirm Password

Account Type: Select "Job Seeker"

Click "REGISTER"

Login with your new account

Complete your profile (skills, experience, resume upload)

Creating an Employer Account
Follow the same registration process

Select Account Type: "Employer"

After login, complete your company profile:

Company Name

Industry

Location

Contact details

Company description

Creating a Recruiter Account
Recruiter accounts are typically created by Admin or Employers

Contact your system administrator to create a recruiter account

Quick Start Guide
For Job Seekers
Step 1: Complete Your Profile

Go to MY PROFILE from the dashboard

Fill in your personal information

Add your skills (comma-separated)

Add your experience, education, and certifications

Upload your resume (PDF or DOCX)

Click SAVE PROFILE

Step 2: Search for Jobs

Use the search bar to find jobs by title, company, or skills

Use filters by location, industry, or job type

Browse through the job listings

Step 3: Apply for Jobs

Click APPLY FOR JOB on any job you like

Confirm your application

The job will move to MY APPLICATIONS tab

Step 4: Track Your Applications

Go to MY APPLICATIONS tab

Check the status of each application:

Applied → Shortlisted → Interview → Hired

If shortlisted, expect an interview invitation

Step 5: Check Messages

Click MESSAGES button in the navigation menu

Respond to employer messages promptly

For Employers
Step 1: Complete Company Profile

Go to COMPANY PROFILE from the dashboard

Fill in all company information

Add company description and social media links

Click UPDATE COMPANY PROFILE

Step 2: Post a Job

Go to POST NEW JOB section

Fill in job title, location, salary, job type

Add required skills and experience

Write detailed job description and requirements

Click POST JOB

Step 3: Review Applications

Go to MY JOBS section

Click VIEW APPLICATIONS on any job

Review candidate profiles

Use filters to find suitable candidates

Step 4: Shortlist Candidates

Click UPDATE STATUS on promising candidates

Change status from "Applied" to "Shortlisted"

Click SCHEDULE INTERVIEW to set up interviews

Step 5: Hire Candidates

After interview, provide feedback

Change status to "Hired" for selected candidates

Congratulate the candidate via messaging

For Recruiters
Follow the same steps as Employers

You will be working for an assigned company

Contact your employer or admin for company assignment

For Admins
Step 1: Monitor Dashboard

View statistics cards for system overview

Check total users, jobs, applications, verified employers

Step 2: Manage Users

Go to USERS tab

Select any user to manage

Verify employers, toggle active status, or delete users

Step 3: Manage Jobs

Go to JOBS tab

View all jobs in the system

Delete inappropriate jobs if needed

Step 4: Create Backups

Click CREATE BACKUP button

Backup file is saved in the application folder

Use VIEW BACKUPS to see all backups

Use RESTORE to recover from a backup

System Screenshots
Login Screen
[Place screenshot of login screen here]

Job Seeker Dashboard
[Place screenshot of job seeker dashboard here]

Profile Management
[Place screenshot of profile form here]

Job Search & Filters
[Place screenshot of search and filters here]

Applications with Status
[Place screenshot of my applications tab here]

Employer Dashboard
[Place screenshot of employer dashboard here]

Post Job Form
[Place screenshot of post job form here]

Application Management
[Place screenshot of applications list here]

Interview Management
[Place screenshot of interview section here]

Admin Dashboard
[Place screenshot of admin dashboard here]

Messaging System
[Place screenshot of messaging interface here]

Folder Structure
text
job_portal/
│
├── main.py                    # Main application entry point
├── login_window.py            # Login screen
├── db_config.py               # Database configuration
├── database.py                # Database operations
│
├── job_seeker/
│   ├── dashboard.py           # Job seeker dashboard
│   └── profile_window.py      # Profile management
│
├── employer/
│   ├── dashboard.py           # Employer dashboard
│   └── profile_window.py      # Company profile
│
├── recruiter/
│   └── dashboard.py           # Recruiter dashboard
│
├── admin/
│   └── admin_dashboard.py     # Admin dashboard
│
├── messaging/
│   └── messaging.py           # Messaging system
│
├── uploads/
│   └── resumes/               # Uploaded resume files
│
├── backups/                   # Database backup files
│
└── logs/                      # Application logs (optional)
Common Issues & Solutions
Issue	Solution
Application won't start	Make sure Python is installed. Run python --version in Command Prompt
"Module not found" error	Install missing library: pip install PyQt5 or pip install PyMySQL
Database connection error	Check MySQL is running. Verify db_config.py settings are correct
Cannot login	Check email spelling. Password is case-sensitive. Select correct account type
Cannot apply for job	Complete your profile first (skills are required)
Resume upload fails	Ensure file is PDF or DOCX format. Check uploads/resumes folder exists
Jobs not showing	Click REFRESH button. Check your internet connection if using remote DB
Cannot post job	Complete company profile first. Ensure you are verified
Backup fails	Check MySQL is running. Ensure you have write permissions in the folder
Frequently Asked Questions
General Questions
Q1: Is this system free to use?
A: Yes, this is a free desktop application for educational and personal use.

Q2: Can I use this system on multiple computers?
A: Yes, if MySQL database is hosted on a server accessible from multiple machines.

Q3: Is my data secure?
A: Yes, passwords are encrypted using SHA-256 hashing. Your data is stored locally.

Q4: What happens if I forget my password?
A: Contact the system administrator to reset your password.

Job Seeker Questions
Q5: Can I apply for multiple jobs?
A: Yes, you can apply for unlimited jobs. Each application is tracked separately.

Q6: How do I know if an employer viewed my application?
A: Check the status in MY APPLICATIONS tab. Status changes indicate employer action.

Q7: Can I edit my application after submitting?
A: No, applications cannot be edited. Update your profile before applying.

Q8: What file formats are accepted for resume?
A: PDF (.pdf) and Microsoft Word (.docx) only.

Q9: How do I get better job recommendations?
A: Complete your profile with accurate skills, experience, and education.

Employer Questions
Q10: How do I verify my company?
A: Admin will verify your company. Contact your system administrator.

Q11: Can I edit a job after posting?
A: Yes, click EDIT JOB button to modify job details.

Q12: How do I close a job position?
A: Click CLOSE/REOPEN JOB button and select Close.

Q13: Can I delete a job?
A: Yes, click DELETE JOB button. This will also delete all applications for that job.

Q14: How do I schedule an interview?
A: Click SCHEDULE INTERVIEW button on the application, select date and time.

Recruiter Questions
Q15: How am I different from an Employer?
A: Recruiters work for/represent a company but do not own the company profile.

Q16: Can I edit company information?
A: Typically no. Recruiters have view-only access to company profiles.

Admin Questions
Q17: How do I create a backup?
A: Click CREATE BACKUP button in the Admin Dashboard.

Q18: How do I restore from a backup?
A: Click VIEW BACKUPS, select a backup file, click RESTORE SELECTED.

Q19: Can I delete a user?
A: Yes, select the user and click DELETE USER. This action cannot be undone.

Q20: How do I verify an employer?
A: Select the employer from users list, click VERIFY EMPLOYER button.

Contact & Support
For Technical Support
If you encounter any issues not covered in this README:

Developer Name: [Your Name]

Email: [Your Email Address]

Project Supervisor: [Supervisor Name]

Report Issues
When reporting an issue, please provide:

Your operating system (Windows 10/11)

Python version (python --version)

MySQL version

Screenshot of the error message

Steps to reproduce the issue

Documentation
User Guide: Complete user guide with detailed instructions

Technical Documentation: For developers and system administrators

Version Information
Attribute	Value
Application Name	Job Portal Management System
Version	1.0
Release Date	June 2026
Developer	[Your Name]
Project Type	Final Year Project
License
This project is developed for educational purposes as a Final Year Project. All rights reserved.

Acknowledgments
Python and PyQt5 for the GUI framework

MySQL for database management

All testers and users who provided feedback

Thank You
Thank you for using the Job Portal Management System!

We hope this system helps make your recruitment process easier and more efficient.
