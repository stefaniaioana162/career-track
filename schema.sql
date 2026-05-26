DROP TABLE IF EXISTS applications;

CREATE TABLE applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT NOT NULL,
    job_title TEXT NOT NULL,
    location TEXT,
    work_type TEXT NOT NULL,
    platform TEXT NOT NULL,
    application_date TEXT NOT NULL,
    status TEXT NOT NULL,
    job_link TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
