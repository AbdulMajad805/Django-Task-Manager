# Django Task Manager

A full-stack task management web application built with **Django**, **PostgreSQL**, and **Bootstrap 5**. Users can register, log in, create projects with cover images, and manage tasks with status tracking.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-6.1-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)

## Features

- 🔐 **User Authentication** — Registration, login, logout with Django's built-in auth
- 📁 **Projects** — Create projects with name, description, and cover image
- ✅ **Tasks** — Add tasks to projects with status (To Do / In Progress / Done) and due dates
- ⚡ **Quick Actions** — Mark tasks as done with one click, delete with confirmation
- 📄 **Pagination** — Dashboard paginates projects (6 per page)
- 💬 **Flash Messages** — Success/warning toasts for every action
- 🛠️ **Custom Admin** — Search, filter, and inline-edit in Django admin
- 🧪 **Tests** — Unit tests for permissions and views
- 🚀 **Production Ready** — WhiteNoise for static files, Gunicorn, Render deployment

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.1 |
| Database | PostgreSQL |
| Frontend | Django Templates + Bootstrap 5 |
| Static Files | WhiteNoise |
| Server | Gunicorn |
| Hosting | Render |

## Project Structure
```text
django-task-manager/
├── manage.py
├── requirements.txt
├── templates/
│ └── base.html
├── taskmanager/ # Project settings
├── users/ # Custom user model + registration
├── projects/ # Projects app
├── tasks/ # Tasks app
└── media/ # Uploaded cover images
```

## Getting Started (Local)

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/django-task-manager.git
cd django-task-manager
```

### 2. Create  Vitual Environment
```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
.venv\Scripts\activate           # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL
- Create a database in PostgreSQL, then update taskmanager/settings.py with your credentials.

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create a superuser
```bash
python manage.py createsuperuser
```

### 7. Run the server
```bash
python manage.py runserver
```
- Visit http://127.0.0.1:8000/ 🎉

## 🧪 Running Tests
```bash
python manage.py test
```

## 🌐 Live Demo
- Deployed on Render: https://YOUR-APP-NAME.onrender.com

## 👤 Author
### Abdul Majid
- GitHub: @AbdulMajid805

## 📝 License
- This project is open source and available under the MIT License.