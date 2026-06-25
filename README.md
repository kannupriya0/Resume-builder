# Resume Builder — Django Project

Rebuilt from the MCA 6th Sem project synopsis (GNDU, 2024).

## Tech Stack
- **Backend:** Python 3 + Django
- **Frontend:** HTML, CSS (custom), Bootstrap-compatible, JavaScript
- **Database:** SQLite (Django ORM)
- **PDF Export:** WeasyPrint (optional) or browser print-to-PDF

## Database Schema (matches synopsis exactly)
| Table      | Key Fields                                                    |
|------------|---------------------------------------------------------------|
| User       | Django's built-in User model (id, username, email, name...)  |
| Resume     | resume_id, user_id (FK), resume_title, summary, timestamps   |
| Education  | education_id, resume_id (FK), institution, degree, dates     |
| Experience | experience_id, resume_id (FK), company, position, dates      |
| Skill      | skill_id, resume_id (FK), skill_name, proficiency            |

## Features Implemented
- User registration & login (auth)
- Admin panel (/admin)
- Create / Edit / Delete resumes
- Add/remove Education, Experience, Skills
- Live preview page
- PDF download (WeasyPrint) OR print-to-PDF fallback
- Fully responsive layout

## Setup & Run

```bash
# 1. Install dependencies
pip install django weasyprint

# 2. Apply migrations
python manage.py migrate

# 3. Create admin user
python manage.py createsuperuser

# 4. Run the server
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

Admin panel: http://127.0.0.1:8000/admin/

## PDF Export Note
WeasyPrint requires system libraries. If PDF download fails, use the
"Print" button on the preview page and choose "Save as PDF" in your browser.

## Project Structure
```
resume_builder/
├── manage.py
├── db.sqlite3
├── resume_builder/        ← Django settings & root URLs
│   ├── settings.py
│   └── urls.py
├── builder/               ← Main app
│   ├── models.py          ← Resume, Education, Experience, Skill
│   ├── views.py           ← All views
│   ├── forms.py           ← All forms
│   ├── urls.py            ← App URL patterns
│   └── admin.py           ← Admin config
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── dashboard.html
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   └── resume/
│       ├── create.html
│       ├── edit.html
│       ├── preview.html
│       ├── pdf_template.html
│       └── confirm_delete.html
└── static/
    └── css/style.css
```
