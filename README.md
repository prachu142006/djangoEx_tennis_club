# Django Tennis Club

A simple Django web application for listing tennis club members and viewing
member details.

## Features

- View all members
- View a member's details
- Django admin support for managing members
- SQLite database storage

## Tech Stack

- Python
- Django 6.1.4
- SQLite
- Django templates

## Project Structure

```text
djangoExample/
└── my_tennis_club/
    ├── manage.py
    ├── db.sqlite3
    ├── my_tennis_club/
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── members/
        ├── admin.py
        ├── models.py
        ├── views.py
        ├── urls.py
        ├── migrations/
        └── templates/
```

## Requirements

- Python 3.12 or later
- Django 6.1.4

## Setup

1. Open a terminal in the project directory:

   ```powershell
   cd C:\Users\prach\Downloads\djangoExample
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install Django:

   ```powershell
   py -m pip install django==6.1.4
   ```

4. Move to the Django project folder:

   ```powershell
   cd my_tennis_club
   ```

5. Apply database migrations:

   ```powershell
   py manage.py migrate
   ```

6. Start the development server:

   ```powershell
   py manage.py runserver
   ```

## Application URLs

| URL | Description |
| --- | --- |
| <http://127.0.0.1:8000/members/> | Lists all tennis club members |
| <http://127.0.0.1:8000/members/details/1> | Displays details for member ID 1 |
| <http://127.0.0.1:8000/admin/> | Opens the Django administration site |

## Database

The project uses SQLite. The database file is `my_tennis_club/db.sqlite3`.

The `Member` model has the following fields:

- `firstname`: member's first name
- `lastname`: member's last name

## Django Admin

Create an administrator account:

```powershell
py manage.py createsuperuser
```

Then sign in at <http://127.0.0.1:8000/admin/>.

## Development Commands

```powershell
# Apply model changes
py manage.py makemigrations
py manage.py migrate

# Run the test suite
py manage.py test

# Open the Django shell
py manage.py shell
```
