# CareerTrack

CareerTrack is a Flask web application for tracking job applications.

I built this project because I wanted to practice Flask, SQLite and CRUD operations with a practical idea: keeping job applications organized in one place.

## Main Features

- Add a new job application
- View all saved applications
- Edit application details
- Delete applications
- Search by company, job title or location
- Filter applications by status
- See simple dashboard statistics
- Save data in a local SQLite database

## Application Fields

Each job application can include:

- company name
- job title
- location
- work type: Remote, Hybrid or On-site
- platform: LinkedIn, Indeed, Company Website, Freelancer or Other
- application date
- status: Saved, Applied, Interview, Rejected or Offer
- job link
- notes

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja templates

## Project Structure

```text
careertrack/
├── app.py
├── database.py
├── schema.sql
├── requirements.txt
├── README.md
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── add_application.html
    ├── edit_application.html
    └── application_details.html
```

## How to Run the Project

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
python app.py
```

Open it in the browser:

```text
http://127.0.0.1:5000/
```

## Database

The application uses SQLite.

The database is created automatically when the app starts for the first time. The table structure is stored in `schema.sql`.

You can also recreate the database manually with:

```bash
flask --app app init-db
```

## What I Practiced

With this project, I practiced:

- Flask routing
- working with forms
- SQLite database operations
- CRUD functionality
- search and filtering
- Jinja templates
- building a small dashboard
- writing a simple and organized project structure

## Possible Future Improvements

Some features I could add later:

- export applications to CSV
- add interview dates/reminders
- add statistics by month
- add authentication
- deploy the app online

## Author

Created as a Python and Flask portfolio project.
