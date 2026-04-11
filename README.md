# Jobsly 🧳

A full-stack job portal web application built with Django, where employers can post job listings and job seekers can browse and apply for jobs.

---

## 🚀 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django 5.2 |
| Database | SQLite3 |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Forms | django-crispy-forms + crispy-bootstrap5 |
| Auth | Django Allauth (including Google OAuth) |
| Email | Gmail SMTP |
| Slugs | django-autoslug |

---

## 📋 Features

- **Dual user roles** — Employers and Job Seekers with separate dashboards
- **Job listings** — Employers can create, manage, and delete job posts with category, location, salary, and experience requirements
- **Company profiles** — Employers can register and manage their companies
- **Job applications** — Job seekers can apply with personal details and a resume upload
- **Application tracking** — Status updates: Applied → Under Review → Offered / Rejected
- **User authentication** — Register, login, logout, and Google OAuth via django-allauth
- **Password reset** — Email-based OTP password reset (15-minute expiry)
- **Profile pages** — Per-user profile with slug-based URLs
- **Admin panel** — Full Django admin interface for managing all models
- **Category management** — Admins/employers can add and manage job categories

---

## 🗂️ Project Structure

```
jobsly/
├── job/                  # Main app
│   ├── models.py         # CustomUser, Job, Company, Category, Application, PasswordResetCode
│   ├── views.py          # All view logic
│   ├── urls.py           # App-level URL routing
│   ├── forms.py          # Django forms
│   ├── admin.py          # Admin registrations
│   ├── utils.py          # Helper utilities
│   └── static/           # CSS, JS, images
├── jobsly/               # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── templates/            # HTML templates
└── manage.py
```

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/jobsly.git
cd jobsly

# Install dependencies
pip install django django-allauth django-crispy-forms crispy-bootstrap5 django-autoslug

# Apply migrations
python manage.py migrate

# Create a superuser
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Then visit `http://127.0.0.1:8000` in your browser.

---


## 📄 License

This project was developed as an academic assignment. All rights reserved by the contributors.
