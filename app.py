from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection, init_db
from pathlib import Path

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key"


STATUSES = ["Saved", "Applied", "Interview", "Rejected", "Offer"]
WORK_TYPES = ["Remote", "Hybrid", "On-site"]
PLATFORMS = ["LinkedIn", "Indeed", "Company Website", "Freelancer", "Other"]


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "").strip()

    query = "SELECT * FROM applications WHERE 1=1"
    params = []

    if search:
        query += " AND (company LIKE ? OR job_title LIKE ? OR location LIKE ?)"
        search_value = f"%{search}%"
        params.extend([search_value, search_value, search_value])

    if status_filter:
        query += " AND status = ?"
        params.append(status_filter)

    query += " ORDER BY application_date DESC, id DESC"

    connection = get_db_connection()
    applications = connection.execute(query, params).fetchall()

    total_applications = connection.execute(
        "SELECT COUNT(*) FROM applications"
    ).fetchone()[0]

    interviews = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE status = ?", ("Interview",)
    ).fetchone()[0]

    offers = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE status = ?", ("Offer",)
    ).fetchone()[0]

    rejected = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE status = ?", ("Rejected",)
    ).fetchone()[0]

    connection.close()

    stats = {
        "total": total_applications,
        "interviews": interviews,
        "offers": offers,
        "rejected": rejected,
    }

    return render_template(
        "index.html",
        applications=applications,
        statuses=STATUSES,
        stats=stats,
        search=search,
        status_filter=status_filter,
    )


@app.route("/add", methods=["GET", "POST"])
def add_application():
    if request.method == "POST":
        company = request.form.get("company", "").strip()
        job_title = request.form.get("job_title", "").strip()
        location = request.form.get("location", "").strip()
        work_type = request.form.get("work_type", "").strip()
        platform = request.form.get("platform", "").strip()
        application_date = request.form.get("application_date", "").strip()
        status = request.form.get("status", "").strip()
        job_link = request.form.get("job_link", "").strip()
        notes = request.form.get("notes", "").strip()

        if not company or not job_title or not application_date:
            flash("Please complete the company, job title and application date fields.", "error")
            return redirect(url_for("add_application"))

        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO applications
            (company, job_title, location, work_type, platform, application_date, status, job_link, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (company, job_title, location, work_type, platform, application_date, status, job_link, notes),
        )
        connection.commit()
        connection.close()

        flash("Application added successfully.", "success")
        return redirect(url_for("index"))

    return render_template(
        "add_application.html",
        statuses=STATUSES,
        work_types=WORK_TYPES,
        platforms=PLATFORMS,
    )


@app.route("/application/<int:application_id>")
def application_details(application_id):
    connection = get_db_connection()
    application = connection.execute(
        "SELECT * FROM applications WHERE id = ?", (application_id,)
    ).fetchone()
    connection.close()

    if application is None:
        flash("Application not found.", "error")
        return redirect(url_for("index"))

    return render_template("application_details.html", application=application)


@app.route("/edit/<int:application_id>", methods=["GET", "POST"])
def edit_application(application_id):
    connection = get_db_connection()
    application = connection.execute(
        "SELECT * FROM applications WHERE id = ?", (application_id,)
    ).fetchone()

    if application is None:
        connection.close()
        flash("Application not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        company = request.form.get("company", "").strip()
        job_title = request.form.get("job_title", "").strip()
        location = request.form.get("location", "").strip()
        work_type = request.form.get("work_type", "").strip()
        platform = request.form.get("platform", "").strip()
        application_date = request.form.get("application_date", "").strip()
        status = request.form.get("status", "").strip()
        job_link = request.form.get("job_link", "").strip()
        notes = request.form.get("notes", "").strip()

        if not company or not job_title or not application_date:
            flash("Please complete the company, job title and application date fields.", "error")
            connection.close()
            return redirect(url_for("edit_application", application_id=application_id))

        connection.execute(
            """
            UPDATE applications
            SET company = ?, job_title = ?, location = ?, work_type = ?,
                platform = ?, application_date = ?, status = ?, job_link = ?, notes = ?
            WHERE id = ?
            """,
            (
                company,
                job_title,
                location,
                work_type,
                platform,
                application_date,
                status,
                job_link,
                notes,
                application_id,
            ),
        )
        connection.commit()
        connection.close()

        flash("Application updated successfully.", "success")
        return redirect(url_for("application_details", application_id=application_id))

    connection.close()

    return render_template(
        "edit_application.html",
        application=application,
        statuses=STATUSES,
        work_types=WORK_TYPES,
        platforms=PLATFORMS,
    )


@app.route("/delete/<int:application_id>", methods=["POST"])
def delete_application(application_id):
    connection = get_db_connection()
    connection.execute("DELETE FROM applications WHERE id = ?", (application_id,))
    connection.commit()
    connection.close()

    flash("Application deleted successfully.", "success")
    return redirect(url_for("index"))


@app.cli.command("init-db")
def init_db_command():
    init_db()
    print("Database initialized.")


if __name__ == "__main__":
    if not Path("careertrack.db").exists():
        init_db()

    app.run(debug=True)
