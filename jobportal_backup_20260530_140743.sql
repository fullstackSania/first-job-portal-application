-- Job Portal Database Backup
-- Date: 2026-05-30 14:07:43.892126
-- Database: jobportal_system

SET FOREIGN_KEY_CHECKS=0;


-- Table: applications
DROP TABLE IF EXISTS applications;
CREATE TABLE `applications` (
  `application_id` int NOT NULL AUTO_INCREMENT,
  `job_id` int NOT NULL,
  `seeker_id` int NOT NULL,
  `cover_letter` text,
  `app_status` varchar(50) DEFAULT 'Applied',
  `status_updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `applied_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`application_id`),
  UNIQUE KEY `unique_application` (`job_id`,`seeker_id`),
  KEY `seeker_id` (`seeker_id`),
  CONSTRAINT `applications_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`job_id`) ON DELETE CASCADE,
  CONSTRAINT `applications_ibfk_2` FOREIGN KEY (`seeker_id`) REFERENCES `job_seekers` (`seeker_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO applications (`application_id`, `job_id`, `seeker_id`, `cover_letter`, `app_status`, `status_updated_at`, `applied_date`) VALUES (1, 1, 1, NULL, 'Reviewed', '2026-05-25 18:19:12', '2026-05-22 18:19:12');
INSERT INTO applications (`application_id`, `job_id`, `seeker_id`, `cover_letter`, `app_status`, `status_updated_at`, `applied_date`) VALUES (2, 2, 1, NULL, 'Reviewed', '2026-05-28 19:16:08', '2026-05-18 18:19:12');
INSERT INTO applications (`application_id`, `job_id`, `seeker_id`, `cover_letter`, `app_status`, `status_updated_at`, `applied_date`) VALUES (3, 3, 1, NULL, 'Shortlisted', '2026-05-28 01:53:25', '2026-05-25 18:19:12');
INSERT INTO applications (`application_id`, `job_id`, `seeker_id`, `cover_letter`, `app_status`, `status_updated_at`, `applied_date`) VALUES (4, 4, 1, '', 'Applied', '2026-05-29 16:47:55', '2026-05-29 16:47:55');


-- Table: backup_records
DROP TABLE IF EXISTS backup_records;
CREATE TABLE `backup_records` (
  `backup_id` int NOT NULL AUTO_INCREMENT,
  `backup_filename` varchar(255) NOT NULL,
  `backup_size` bigint DEFAULT NULL,
  `backup_type` enum('full','incremental') DEFAULT 'full',
  `created_by` int DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `restored_at` timestamp NULL DEFAULT NULL,
  `restored_by` int DEFAULT NULL,
  `is_deleted` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`backup_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO backup_records (`backup_id`, `backup_filename`, `backup_size`, `backup_type`, `created_by`, `created_at`, `restored_at`, `restored_by`, `is_deleted`) VALUES (1, 'jobportal_backup_20260529_222149.sql', 23652, 'full', 1, '2026-05-29 22:21:50', NULL, NULL, 0);
INSERT INTO backup_records (`backup_id`, `backup_filename`, `backup_size`, `backup_type`, `created_by`, `created_at`, `restored_at`, `restored_by`, `is_deleted`) VALUES (2, 'jobportal_backup_20260529_230800.sql', 23942, 'full', 1, '2026-05-29 23:08:00', NULL, NULL, 0);


-- Table: employers
DROP TABLE IF EXISTS employers;
CREATE TABLE `employers` (
  `employer_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `company_name` varchar(200) NOT NULL,
  `industry` varchar(100) DEFAULT NULL,
  `location` varchar(200) DEFAULT NULL,
  `contact_phone` varchar(20) DEFAULT NULL,
  `company_description` text,
  `logo_path` varchar(500) DEFAULT NULL,
  `is_verified` tinyint(1) DEFAULT '0',
  `total_jobs_posted` int DEFAULT '0',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `email` varchar(100) DEFAULT '',
  `website_url` varchar(200) DEFAULT NULL,
  `company_size` varchar(50) DEFAULT NULL,
  `founded_year` int DEFAULT NULL,
  `twitter_url` varchar(200) DEFAULT NULL,
  `linkedin_url` varchar(200) DEFAULT NULL,
  `facebook_url` varchar(200) DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `total_hires` int DEFAULT '0',
  `average_rating` decimal(2,1) DEFAULT '0.0',
  PRIMARY KEY (`employer_id`),
  KEY `user_id` (`user_id`),
  KEY `idx_employers_email` (`email`),
  CONSTRAINT `employers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO employers (`employer_id`, `user_id`, `company_name`, `industry`, `location`, `contact_phone`, `company_description`, `logo_path`, `is_verified`, `total_jobs_posted`, `created_at`, `email`, `website_url`, `company_size`, `founded_year`, `twitter_url`, `linkedin_url`, `facebook_url`, `updated_at`, `total_hires`, `average_rating`) VALUES (1, 3, 'gingoretail', 'Information Technology', 'Lahore', '+1 555-555-5555', 'Leading technology company specializing in innovative software solutions', 'https://www.facebook.com/ginkgoretail', 1, 0, '2026-05-24 13:15:26', 'employer@tech.com', 'https://ginkgoretail.com', '1-10', 2010, NULL, NULL, NULL, '2026-05-28 01:49:31', 0, 0.0);
INSERT INTO employers (`employer_id`, `user_id`, `company_name`, `industry`, `location`, `contact_phone`, `company_description`, `logo_path`, `is_verified`, `total_jobs_posted`, `created_at`, `email`, `website_url`, `company_size`, `founded_year`, `twitter_url`, `linkedin_url`, `facebook_url`, `updated_at`, `total_hires`, `average_rating`) VALUES (2, 4, 'Global HR Solutions', 'Human Resources', 'Chicago, IL', '+1 555-777-8888', 'Professional recruitment and HR consulting firm', NULL, 1, 0, '2026-05-24 13:15:26', 'recruiter@hr.com', '', NULL, NULL, NULL, NULL, NULL, '2026-05-28 01:37:30', 0, 0.0);


-- Table: interviews
DROP TABLE IF EXISTS interviews;
CREATE TABLE `interviews` (
  `interview_id` int NOT NULL AUTO_INCREMENT,
  `application_id` int NOT NULL,
  `scheduled_date` date NOT NULL,
  `scheduled_time` time NOT NULL,
  `duration_minutes` int DEFAULT '60',
  `interview_type` varchar(50) DEFAULT 'Online',
  `meeting_link` varchar(500) DEFAULT NULL,
  `interview_location` varchar(300) DEFAULT NULL,
  `interview_status` varchar(50) DEFAULT 'Scheduled',
  `notes` text,
  `interviewer_name` varchar(100) DEFAULT NULL,
  `feedback` text,
  `result` varchar(50) DEFAULT 'Pending',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`interview_id`),
  KEY `application_id` (`application_id`),
  CONSTRAINT `interviews_ibfk_1` FOREIGN KEY (`application_id`) REFERENCES `applications` (`application_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO interviews (`interview_id`, `application_id`, `scheduled_date`, `scheduled_time`, `duration_minutes`, `interview_type`, `meeting_link`, `interview_location`, `interview_status`, `notes`, `interviewer_name`, `feedback`, `result`, `created_at`) VALUES (1, 3, 2026-05-28, 11:00:00, 60, 'Online', '', '', 'Completed', '', '', NULL, NULL, '2026-05-25 19:04:47');
INSERT INTO interviews (`interview_id`, `application_id`, `scheduled_date`, `scheduled_time`, `duration_minutes`, `interview_type`, `meeting_link`, `interview_location`, `interview_status`, `notes`, `interviewer_name`, `feedback`, `result`, `created_at`) VALUES (2, 3, 2026-06-28, 10:00:00, 60, 'In-person', '', '', 'Scheduled', '', '', NULL, 'Pending', '2026-05-28 01:53:08');
INSERT INTO interviews (`interview_id`, `application_id`, `scheduled_date`, `scheduled_time`, `duration_minutes`, `interview_type`, `meeting_link`, `interview_location`, `interview_status`, `notes`, `interviewer_name`, `feedback`, `result`, `created_at`) VALUES (3, 4, 2026-06-01, 13:00:00, 60, 'Online', 'https://googlemeet.com', '', 'Scheduled', '', '', NULL, 'Pending', '2026-05-29 19:46:35');


-- Table: job_seekers
DROP TABLE IF EXISTS job_seekers;
CREATE TABLE `job_seekers` (
  `seeker_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `skills` text,
  `experience_years` decimal(3,1) DEFAULT '0.0',
  `education` text,
  `certifications` text,
  `resume_path` varchar(500) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `email` varchar(100) DEFAULT '',
  `resume_filename` varchar(200) DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `linkedin_url` varchar(200) DEFAULT NULL,
  `github_url` varchar(200) DEFAULT NULL,
  `portfolio_url` varchar(200) DEFAULT NULL,
  `profile_picture` varchar(500) DEFAULT NULL,
  `is_profile_complete` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`seeker_id`),
  KEY `user_id` (`user_id`),
  KEY `idx_job_seekers_email` (`email`),
  CONSTRAINT `job_seekers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `chk_job_seekers_email_format` CHECK (regexp_like(`email`,_utf8mb4'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+.[A-Za-z]{2,}$'))
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO job_seekers (`seeker_id`, `user_id`, `first_name`, `last_name`, `phone`, `city`, `skills`, `experience_years`, `education`, `certifications`, `resume_path`, `created_at`, `email`, `resume_filename`, `updated_at`, `linkedin_url`, `github_url`, `portfolio_url`, `profile_picture`, `is_profile_complete`) VALUES (1, 2, 'Ali', 'Shan', '+1 555-123-4567', 'New York', 'Python, SQL, JavaScript, React', 10.0, 'Bachelor of Science in Computer Science', 'mern, php, co', 'uploads/resumes\resume_2_20260529_012628.pdf', '2026-05-24 13:15:26', 'seeker@email.com', NULL, '2026-05-29 19:41:02', NULL, NULL, NULL, NULL, 0);
INSERT INTO job_seekers (`seeker_id`, `user_id`, `first_name`, `last_name`, `phone`, `city`, `skills`, `experience_years`, `education`, `certifications`, `resume_path`, `created_at`, `email`, `resume_filename`, `updated_at`, `linkedin_url`, `github_url`, `portfolio_url`, `profile_picture`, `is_profile_complete`) VALUES (2, 7, 'ahmad', 'khan', '+923253456134', 'islamabad', 'SEO', 10.0, 'Masters is software engineering', 'SEO , Devops , Web developer', '', '2026-05-29 17:50:51', 'ahmad@khan.com', NULL, '2026-05-29 17:52:18', '', '', '', NULL, 1);


-- Table: job_views
DROP TABLE IF EXISTS job_views;
CREATE TABLE `job_views` (
  `view_id` int NOT NULL AUTO_INCREMENT,
  `job_id` int NOT NULL,
  `viewer_ip` varchar(45) DEFAULT NULL,
  `viewed_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`view_id`),
  KEY `idx_job_views_job` (`job_id`),
  KEY `idx_job_views_date` (`viewed_at`),
  CONSTRAINT `job_views_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`job_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO job_views (`view_id`, `job_id`, `viewer_ip`, `viewed_at`, `user_id`) VALUES (1, 1, '127.0.0.1', '2026-04-27 18:38:59', NULL);
INSERT INTO job_views (`view_id`, `job_id`, `viewer_ip`, `viewed_at`, `user_id`) VALUES (2, 2, '127.0.0.1', '2026-05-03 18:38:59', NULL);
INSERT INTO job_views (`view_id`, `job_id`, `viewer_ip`, `viewed_at`, `user_id`) VALUES (3, 3, '127.0.0.1', '2026-04-30 18:38:59', NULL);


-- Table: jobs
DROP TABLE IF EXISTS jobs;
CREATE TABLE `jobs` (
  `job_id` int NOT NULL AUTO_INCREMENT,
  `employer_id` int NOT NULL,
  `title` varchar(200) NOT NULL,
  `description` text NOT NULL,
  `requirements` text NOT NULL,
  `location` varchar(200) DEFAULT NULL,
  `salary_min` int DEFAULT NULL,
  `salary_max` int DEFAULT NULL,
  `job_type` varchar(50) DEFAULT 'Full-time',
  `is_featured` tinyint(1) DEFAULT '0',
  `is_active` tinyint(1) DEFAULT '1',
  `views_count` int DEFAULT '0',
  `applications_count` int DEFAULT '0',
  `posted_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `experience_required` varchar(100) DEFAULT NULL,
  `education_required` varchar(100) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `skills_required` text,
  `closing_date` date DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`job_id`),
  KEY `employer_id` (`employer_id`),
  CONSTRAINT `jobs_ibfk_1` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`employer_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO jobs (`job_id`, `employer_id`, `title`, `description`, `requirements`, `location`, `salary_min`, `salary_max`, `job_type`, `is_featured`, `is_active`, `views_count`, `applications_count`, `posted_date`, `experience_required`, `education_required`, `category`, `skills_required`, `closing_date`, `updated_at`) VALUES (1, 1, 'Senior Software Engineer', 'We are looking for an experienced software engineer to join our dynamic team. You will be responsible for designing and developing scalable web applications.', '5+ years of experience with Python/Django, strong problem-solving skills, experience with cloud platforms (AWS/GCP)', 'San Francisco, CA', 120000, 180000, 'Full-time', 1, 1, 1, 0, '2026-05-24 13:15:26', NULL, NULL, NULL, NULL, NULL, '2026-05-28 01:37:31');
INSERT INTO jobs (`job_id`, `employer_id`, `title`, `description`, `requirements`, `location`, `salary_min`, `salary_max`, `job_type`, `is_featured`, `is_active`, `views_count`, `applications_count`, `posted_date`, `experience_required`, `education_required`, `category`, `skills_required`, `closing_date`, `updated_at`) VALUES (2, 1, 'Frontend Developer', 'Join our frontend team to build beautiful and responsive user interfaces.', '3+ years experience with React, HTML5, CSS3, JavaScript, understanding of modern frontend architecture', 'Remote', 80000, 120000, 'Remote', 0, 0, 1, 0, '2026-05-24 13:15:26', NULL, NULL, NULL, NULL, NULL, '2026-05-28 01:52:24');
INSERT INTO jobs (`job_id`, `employer_id`, `title`, `description`, `requirements`, `location`, `salary_min`, `salary_max`, `job_type`, `is_featured`, `is_active`, `views_count`, `applications_count`, `posted_date`, `experience_required`, `education_required`, `category`, `skills_required`, `closing_date`, `updated_at`) VALUES (3, 1, 'DevOps Engineer', 'Looking for a DevOps engineer to manage our cloud infrastructure and CI/CD pipelines.', 'Experience with Docker, Kubernetes, Jenkins, AWS/Azure, infrastructure as code (Terraform)', 'San Francisco, CA', 110000, 160000, 'Full-time', 0, 1, 1, 0, '2026-05-24 13:15:26', NULL, NULL, NULL, NULL, NULL, '2026-05-28 01:37:31');
INSERT INTO jobs (`job_id`, `employer_id`, `title`, `description`, `requirements`, `location`, `salary_min`, `salary_max`, `job_type`, `is_featured`, `is_active`, `views_count`, `applications_count`, `posted_date`, `experience_required`, `education_required`, `category`, `skills_required`, `closing_date`, `updated_at`) VALUES (4, 1, 'SEO', 'We’re looking for a motivated SEO Executive to improve website rankings and drive organic traffic.Responsibilities:Perform on-page and off-page SEO to boost search visibilityConduct keyword research and support content strategyIdentify and fix technical SEO issuesBuild backlinks and analyze competitor performanceTrack and report progress using Google Analytics and Search Console', 'Basic knowledge of SEO tools like Ahrefs, SEMrush, Google AnalyticsFamiliarity with WordPress and basic HTML/CSSStrong written and verbal communication skillsEager to learn and keep up with SEO trendsIf you enjoy digital marketing and problem-solving, apply now', 'johar town,, lahore', 40000, 120000, 'Full-time', 0, 1, 0, 1, '2026-05-28 01:51:15', '2 year', '', 'marketing', 'SQL, Python', NULL, '2026-05-29 16:47:55');
INSERT INTO jobs (`job_id`, `employer_id`, `title`, `description`, `requirements`, `location`, `salary_min`, `salary_max`, `job_type`, `is_featured`, `is_active`, `views_count`, `applications_count`, `posted_date`, `experience_required`, `education_required`, `category`, `skills_required`, `closing_date`, `updated_at`) VALUES (5, 2, 'Registered Nurse', 'We are looking for a compassionate and dedicated Registered Nurse to join our healthcare team. The RN will provide high-quality patient care, administer medications and treatments, monitor vital signs, and maintain accurate medical records. You will work closely with doctors and other staff to ensure patient safety, comfort, and recovery. Strong communication skills and a calm attitude under pressure are essential.', ' Valid RN license from relevant nursing council/authority,Diploma or BSN in Nursing from an accredited institution,1-2 years clinical experience preferred, fresh graduates with good internship record can apply,Knowledge of patient care procedures, CPR, IV therapy, and basic medical equipment.', 'islamabad', 40000, 70000, 'Full-time', 0, 1, 0, 0, '2026-05-29 21:19:53', '', '', '', '', NULL, '2026-05-29 21:19:53');


-- Table: messages
DROP TABLE IF EXISTS messages;
CREATE TABLE `messages` (
  `message_id` int NOT NULL AUTO_INCREMENT,
  `sender_id` int NOT NULL,
  `receiver_id` int NOT NULL,
  `message_text` text NOT NULL,
  `is_read` tinyint(1) DEFAULT '0',
  `sent_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`message_id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO messages (`message_id`, `sender_id`, `receiver_id`, `message_text`, `is_read`, `sent_at`) VALUES (1, 2, 4, 'hi hskgjseigidjfnkdjgnsegkfndkf', 0, '2026-05-25 12:40:46');
INSERT INTO messages (`message_id`, `sender_id`, `receiver_id`, `message_text`, `is_read`, `sent_at`) VALUES (2, 2, 4, 'hi gdkjghkhkjbndjgshgnsdf', 0, '2026-05-25 12:41:00');
INSERT INTO messages (`message_id`, `sender_id`, `receiver_id`, `message_text`, `is_read`, `sent_at`) VALUES (3, 2, 4, 'hi!  this is sania', 0, '2026-05-25 12:46:15');
INSERT INTO messages (`message_id`, `sender_id`, `receiver_id`, `message_text`, `is_read`, `sent_at`) VALUES (4, 3, 2, 'hi! this is sania ', 0, '2026-05-25 19:02:03');
INSERT INTO messages (`message_id`, `sender_id`, `receiver_id`, `message_text`, `is_read`, `sent_at`) VALUES (5, 4, 2, 'hi! how are you?', 0, '2026-05-27 20:00:58');


-- Table: notifications
DROP TABLE IF EXISTS notifications;
CREATE TABLE `notifications` (
  `notification_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `title` varchar(200) NOT NULL,
  `message_text` text NOT NULL,
  `notification_type` varchar(50) DEFAULT 'system',
  `is_read` tinyint(1) DEFAULT '0',
  `related_id` int DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`notification_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;


-- Table: ratings
DROP TABLE IF EXISTS ratings;
CREATE TABLE `ratings` (
  `rating_id` int NOT NULL AUTO_INCREMENT,
  `from_user_id` int NOT NULL,
  `to_user_id` int NOT NULL,
  `application_id` int DEFAULT NULL,
  `rating_value` int NOT NULL,
  `review_text` text,
  `rating_type` varchar(50) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`rating_id`),
  KEY `from_user_id` (`from_user_id`),
  KEY `to_user_id` (`to_user_id`),
  KEY `application_id` (`application_id`),
  CONSTRAINT `ratings_ibfk_1` FOREIGN KEY (`from_user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `ratings_ibfk_2` FOREIGN KEY (`to_user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `ratings_ibfk_3` FOREIGN KEY (`application_id`) REFERENCES `applications` (`application_id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO ratings (`rating_id`, `from_user_id`, `to_user_id`, `application_id`, `rating_value`, `review_text`, `rating_type`, `created_at`) VALUES (1, 2, 3, 4, 5, 'very good experience', 'seeker_to_employer', '2026-05-29 20:10:42');
INSERT INTO ratings (`rating_id`, `from_user_id`, `to_user_id`, `application_id`, `rating_value`, `review_text`, `rating_type`, `created_at`) VALUES (2, 2, 3, 3, 5, 'excellent', 'seeker_to_employer', '2026-05-29 20:37:24');
INSERT INTO ratings (`rating_id`, `from_user_id`, `to_user_id`, `application_id`, `rating_value`, `review_text`, `rating_type`, `created_at`) VALUES (3, 3, 2, 4, 5, 'excellent', 'employer_to_seeker', '2026-05-29 20:38:06');


-- Table: saved_jobs
DROP TABLE IF EXISTS saved_jobs;
CREATE TABLE `saved_jobs` (
  `saved_id` int NOT NULL AUTO_INCREMENT,
  `job_id` int NOT NULL,
  `seeker_id` int NOT NULL,
  `saved_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`saved_id`),
  UNIQUE KEY `unique_saved` (`job_id`,`seeker_id`),
  KEY `seeker_id` (`seeker_id`),
  CONSTRAINT `saved_jobs_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`job_id`) ON DELETE CASCADE,
  CONSTRAINT `saved_jobs_ibfk_2` FOREIGN KEY (`seeker_id`) REFERENCES `job_seekers` (`seeker_id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO saved_jobs (`saved_id`, `job_id`, `seeker_id`, `saved_date`) VALUES (2, 1, 1, '2026-05-27 22:39:51');
INSERT INTO saved_jobs (`saved_id`, `job_id`, `seeker_id`, `saved_date`) VALUES (4, 1, 2, '2026-05-29 17:52:36');


-- Table: users
DROP TABLE IF EXISTS users;
CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `name` varchar(100) NOT NULL,
  `role` varchar(20) NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `last_login` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (1, 'admin@jobportal.com', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'System Administrator', 'admin', 1, '2026-05-24 13:15:26', '2026-05-30 14:06:25');
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (2, 'seeker@email.com', '551fc2b3d9634d79ed6191c13446ad02b53d69e0771836e7f86e9ea9171ccba7', 'John Smith', 'seeker', 1, '2026-05-24 13:15:26', '2026-05-29 20:36:41');
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (3, 'employer@tech.com', '5e326475889cb6f01b32381e7502e9694bcad416e3d39ddc57fffe68461d8419', 'Tech Corp', 'employer', 1, '2026-05-24 13:15:26', '2026-05-29 21:14:13');
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (4, 'recruiter@hr.com', '5006bc9c4a11684307bb20e04a22625a69a47553943bef5a435c26dbbc6b5da8', 'Sarah Johnson', 'recruiter', 1, '2026-05-24 13:15:26', '2026-05-29 22:28:59');
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (5, 'ali', '1843142582894dbf0147fdc7a00e84dbf32e2e49ab5deee36b789ed50b712029', 'sahil', 'employer', 1, '2026-05-29 16:59:04', NULL);
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (6, 'Ahmad@seeker.com', '306098fa01257f8e4809cbdfca258d8c22c7fb12937cc2616ef06aa20fd8008e', 'ahmad khan', 'seeker', 1, '2026-05-29 17:01:24', NULL);
INSERT INTO users (`user_id`, `email`, `password`, `name`, `role`, `is_active`, `created_at`, `last_login`) VALUES (7, 'ahmad@khan.com', '306098fa01257f8e4809cbdfca258d8c22c7fb12937cc2616ef06aa20fd8008e', 'ahmad khan', 'seeker', 1, '2026-05-29 17:50:51', '2026-05-29 17:51:18');


SET FOREIGN_KEY_CHECKS=1;
